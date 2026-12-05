"""Gera e publica 1 Reel - CORRIGIDO v2
Comando: python -m fabrica_produtos.reels_publicar [--so ID]
- Facebook: POST /{page_id}/video_reels com token da PAGINA (pega via /{page_id}?fields=access_token)
- Instagram: sobe o video para um host publico temporario (0x0.st) -> cria container REELS -> publica
Sem commit, sem Pages.
"""
import os, sys, json, subprocess, textwrap, time
from pathlib import Path
import requests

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
        font_big = ImageFont.load_default(); font_small = font_big
    linhas = textwrap.wrap(tema, width=22)
    y = 700
    for linha in linhas:
        d.text((80, y), linha, font=font_big, fill=(255,255,255)); y += 100
    d.text((80, y+40), "Fabrica de Produtos Digitais", font=font_small, fill=(255,209,102))
    d.text((80, 1750), "Marca humana FPD", font=font_small, fill=(180,180,180))
    img_path = "reels/capa.png"; img.save(img_path)
    video = "reels/reel.mp4"
        try:
            subprocess.run(["ffmpeg","-y","-framerate","1","-loop","1","-i",img_path,"-t","10","-vf","scale=1080:1920","-pix_fmt","yuv420p","-movflags","+faststart",video], check=True, capture_output=True, timeout=30)
        except Exception as e:
            print(f"ffmpeg falhou em 30s, usando imagem como fallback: {e}")
            return img_path, tema
    Path("reels/legenda.txt").write_text(f"{tema}\n\nMarca humana FPD", encoding="utf-8")
    print(f"Video gerado: {video} | Tema: {tema}")
    return video, tema

def get_page_token(user_token, page_id):
    """Troca token do usuario pelo token da Pagina - necessario para publicar Reels."""
    r = requests.get(f"https://graph.facebook.com/v21.0/{page_id}", params={"fields": "access_token", "access_token": user_token}, timeout=30)
    print(f"Get Page Token: {r.status_code} {r.text[:300]}")
    if r.status_code == 200:
        return r.json().get("access_token", user_token)
    return user_token

def publicar_facebook(video_path, legenda, user_token, page_id):
    page_token = get_page_token(user_token, page_id)
    print("Publicando Reels no Facebook via /video_reels ...")
    with open(video_path, "rb") as f:
        r = requests.post(f"https://graph.facebook.com/v21.0/{page_id}/video_reels",
            data={"access_token": page_token, "description": legenda, "published": "true"},
            files={"file": f}, timeout=180)
    print(f"Facebook video_reels: {r.status_code} {r.text[:500]}")
    return r.status_code in (200, 201)

def subir_host_temporario(video_path):
    """Sobe video para 0x0.st para ter video_url publica para o Instagram."""
    print("Subindo video para host temporario para o Instagram...")
    with open(video_path, "rb") as f:
        r = requests.post("https://0x0.st", files={"file": f}, timeout=120)
    print(f"Host temporario: {r.status_code} {r.text[:200]}")
    if r.status_code == 200 and r.text.strip().startswith("http"):
        return r.text.strip()
    return None

def publicar_instagram(video_path, legenda, user_token, ig_id):
    video_url = subir_host_temporario(video_path)
    if not video_url:
        print("Instagram: nao conseguiu video_url publica, pulando Instagram (video fica no Artifact).")
        return False
    print(f"Criando container Instagram REELS com {video_url} ...")
    r = requests.post(f"https://graph.facebook.com/v21.0/{ig_id}/media",
        data={"access_token": user_token, "media_type": "REELS", "video_url": video_url, "caption": legenda}, timeout=60)
    print(f"Instagram container: {r.status_code} {r.text[:500]}")
    if r.status_code != 200:
        return False
    creation_id = r.json().get("id")
    # Espera processar (ate 90s)
    for i in range(18):
        time.sleep(5)
        s = requests.get(f"https://graph.facebook.com/v21.0/{creation_id}", params={"fields": "status_code", "access_token": user_token}, timeout=30)
        print(f"Instagram status check {i+1}: {s.text[:300]}")
        if s.json().get("status_code") == "FINISHED":
            break
    print("Publicando container Instagram...")
    p = requests.post(f"https://graph.facebook.com/v21.0/{ig_id}/media_publish",
        data={"access_token": user_token, "creation_id": creation_id}, timeout=60)
    print(f"Instagram publish: {p.status_code} {p.text[:500]}")
    return p.status_code == 200

def main():
    args = sys.argv[1:]
    print(f"Run ARGS={' '.join(args)}")
    user_token = os.environ.get("META_LONG_LIVED_TOKEN","")
    page_id = os.environ.get("FB_PAGE_ID","")
    ig_id = os.environ.get("INSTAGRAM_ACCOUNT_ID","")
    dry = os.environ.get("REELS_DRY_RUN","false").lower() == "true"
    video, tema = gerar_video()
    legenda = Path("reels/legenda.txt").read_text(encoding="utf-8") if Path("reels/legenda.txt").exists() else tema
    if dry or not user_token:
        print(f"DRY_RUN ou sem token - nao publica. Video em: {video}")
        return 0
    ok_fb = False; ok_ig = False
    if page_id:
        try: ok_fb = publicar_facebook(video, legenda, user_token, page_id)
        except Exception as e: print(f"Falha Facebook: {e}")
    if ig_id:
        try: ok_ig = publicar_instagram(video, legenda, user_token, ig_id)
        except Exception as e: print(f"Falha Instagram: {e}")
    print(f"Resultado: Facebook={'OK' if ok_fb else 'FALHOU'} | Instagram={'OK' if ok_ig else 'FALHOU'}")
    # Nao falha o workflow se um dos dois falhar - deixa o video no Artifact para postar manual
    return 0
if __name__ == "__main__":
    sys.exit(main())
