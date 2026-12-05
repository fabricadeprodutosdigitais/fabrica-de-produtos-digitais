"""Gera e publica 1 Reel - v2.6 - Facebook transfer com Content-Length + X-Entity-Length espera ate 5min p/ FINISHED com Authorization no transfer + Instagram via tmpfiles.org
Facebook: /video_reels upload_phase=start -> transfer -> finish
Instagram: /media upload_phase=start -> transfer -> finish -> media_publish
Sem 0x0.st, sem host temporario. Sem commit, sem Pages.
"""
import os, sys, json, subprocess, textwrap, time
from pathlib import Path
import requests
GRAPH = "https://graph.facebook.com/v21.0"

def gerar_video():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs("reels", exist_ok=True)
    roteiro = {"tema": "Rotina simples para um dia produtivo"}
    if Path("reels/roteiro.json").exists():
        try:
            roteiro = json.loads(Path("reels/roteiro.json").read_text(encoding="utf-8"))
        except Exception:
            pass
    tema = roteiro.get("tema", "Rotina simples")
    img = Image.new("RGB", (1080, 1920), (11, 15, 30))
    d = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 42)
    except Exception:
        font_big = ImageFont.load_default()
        font_small = font_big
    linhas = textwrap.wrap(tema, width=22)
    y = 700
    for linha in linhas:
        d.text((80, y), linha, font=font_big, fill=(255, 255, 255))
        y += 100
    d.text((80, y + 40), "Fabrica de Produtos Digitais", font=font_small, fill=(255, 209, 102))
    d.text((80, 1750), "Marca humana FPD", font=font_small, fill=(180, 180, 180))
    img_path = "reels/capa.png"
    img.save(img_path)
    video = "reels/reel.mp4"
    Path("reels/legenda.txt").write_text(tema + "\n\nMarca humana FPD", encoding="utf-8")
    try:
        subprocess.run(["ffmpeg", "-y", "-framerate", "1", "-loop", "1", "-i", img_path, "-t", "10",
            "-vf", "scale=1080:1920", "-pix_fmt", "yuv420p", "-movflags", "+faststart", video],
            check=True, capture_output=True, timeout=30)
        print("Video gerado: " + video + " | Tema: " + tema)
        return video, tema
    except Exception as e:
        print("ffmpeg falhou em 30s, usando imagem como fallback: " + str(e))
        return img_path, tema

def get_page_token(user_token, page_id):
    r = requests.get(GRAPH + "/" + page_id, params={"fields": "access_token", "access_token": user_token}, timeout=20)
    print("Get Page Token: " + str(r.status_code))
    if r.status_code == 200:
        return r.json().get("access_token", user_token)
    return user_token

def publicar_facebook(video_path, legenda, user_token, page_id):
    page_token = get_page_token(user_token, page_id)
    file_size = os.path.getsize(video_path)
    print("Facebook: start upload_phase, file_size=" + str(file_size))
    r = requests.post(GRAPH + "/" + page_id + "/video_reels",
        data={"access_token": page_token, "upload_phase": "start", "file_size": file_size}, timeout=60)
    print("Facebook start: " + str(r.status_code) + " " + r.text[:600])
    if r.status_code != 200:
        return False
    data = r.json()
    video_id = data.get("video_id")
    upload_url = data.get("upload_url")
    if not video_id or not upload_url:
        print("Facebook: sem video_id/upload_url")
        return False
    print("Facebook: transfer...")
    with open(video_path, "rb") as f:
        chunk = f.read()
    # rupload exige: Content-Length + X-Entity-Length juntos, + Offset + Authorization
    r2 = requests.post(upload_url,
        headers={"Authorization": "OAuth " + page_token,
                 "Offset": "0",
                 "File-Size": str(file_size),
                 "Content-Length": str(len(chunk)),
                 "X-Entity-Length": str(file_size),
                 "X-Entity-Type": "video/mp4"},
        data=chunk, timeout=180)
    print("Facebook transfer: " + str(r2.status_code) + " " + r2.text[:400])
    print("Facebook: finish...")
    r3 = requests.post(GRAPH + "/" + page_id + "/video_reels",
        data={"access_token": page_token, "upload_phase": "finish", "video_id": video_id,
              "video_state": "PUBLISHED", "description": legenda}, timeout=60)
    print("Facebook finish: " + str(r3.status_code) + " " + r3.text[:600])
    return r3.status_code == 200

def subir_tmpfiles(video_path):
    """Sobe para tmpfiles.org (ainda funciona) para ter video_url publica p/ Instagram."""
    print("Subindo video para tmpfiles.org para o Instagram...")
    try:
        with open(video_path, "rb") as f:
            r = requests.post("https://tmpfiles.org/api/v1/upload", files={"file": f}, timeout=120)
        print("tmpfiles: " + str(r.status_code) + " " + r.text[:400])
        if r.status_code == 200:
            url = r.json().get("data", {}).get("url", "")
            # tmpfiles retorna https://tmpfiles.org/123/arquivo.mp4 -> troca para download direto
            if url:
                url = url.replace("https://tmpfiles.org/", "https://tmpfiles.org/dl/")
                return url
    except Exception as e:
        print("tmpfiles falhou: " + str(e))
    # Fallback 2: transfer.sh
    try:
        print("Tentando transfer.sh como fallback...")
        with open(video_path, "rb") as f:
            r = requests.put("https://transfer.sh/reel.mp4", data=f, timeout=120)
        print("transfer.sh: " + str(r.status_code) + " " + r.text[:200])
        if r.status_code == 200 and r.text.strip().startswith("http"):
            return r.text.strip()
    except Exception as e:
        print("transfer.sh falhou: " + str(e))
    return None


def publicar_instagram(video_path, legenda, user_token, ig_id):
    video_url = subir_tmpfiles(video_path)
    if not video_url:
        print("Instagram: nao conseguiu video_url publica, pulando Instagram.")
        return False
    print("Criando container Instagram REELS com " + video_url)
    r = requests.post(GRAPH + "/" + ig_id + "/media",
        data={"access_token": user_token, "media_type": "REELS", "video_url": video_url, "caption": legenda},
        timeout=60)
    print("Instagram container: " + str(r.status_code) + " " + r.text[:600])
    if r.status_code != 200:
        return False
    creation_id = r.json().get("id")
    pronto = False
    for i in range(60):
        time.sleep(5)
        s = requests.get(GRAPH + "/" + creation_id,
            params={"fields": "status_code", "access_token": user_token}, timeout=30)
        print("Instagram status " + str(i + 1) + ": " + s.text[:300])
        code_status = s.json().get("status_code", "")
        if code_status == "FINISHED":
            pronto = True
            break
        if code_status in ("ERROR", "EXPIRED"):
            print("Instagram: container com erro, abortando publish")
            return False
    if not pronto:
        print("Instagram: ainda IN_PROGRESS apos 5min, tentando publish mesmo assim (Meta pode aceitar)")
    
    print("Instagram: media_publish...")
    p = requests.post(GRAPH + "/" + ig_id + "/media_publish",
        data={"access_token": user_token, "creation_id": creation_id}, timeout=60)
    print("Instagram publish: " + str(p.status_code) + " " + p.text[:600])
    return p.status_code == 200


def main():
    args = sys.argv[1:]
    print("Run ARGS=" + " ".join(args))
    user_token = os.environ.get("META_LONG_LIVED_TOKEN", "")
    page_id = os.environ.get("FB_PAGE_ID", "")
    ig_id = os.environ.get("INSTAGRAM_ACCOUNT_ID", "")
    dry = os.environ.get("REELS_DRY_RUN", "false").lower() == "true"
    video, tema = gerar_video()
    legenda = Path("reels/legenda.txt").read_text(encoding="utf-8") if Path("reels/legenda.txt").exists() else tema
    if dry or not user_token:
        print("DRY_RUN ou sem token - nao publica. Video em: " + video)
        return 0
    ok_fb = False
    ok_ig = False
    if page_id:
        try:
            ok_fb = publicar_facebook(video, legenda, user_token, page_id)
        except Exception as e:
            print("Falha Facebook: " + str(e))
    if ig_id:
        try:
            ok_ig = publicar_instagram(video, legenda, user_token, ig_id)
        except Exception as e:
            print("Falha Instagram: " + str(e))
    print("Resultado: Facebook=" + ("OK" if ok_fb else "FALHOU") + " | Instagram=" + ("OK" if ok_ig else "FALHOU"))
    return 0

if __name__ == "__main__":
    sys.exit(main())
