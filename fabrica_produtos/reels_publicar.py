"""Gera e publica 1 Reel - comando: python -m fabrica_produtos.reels_publicar [--so ID]
Sem commit, sem Pages. Usa META_LONG_LIVED_TOKEN / FB_PAGE_ID / INSTAGRAM_ACCOUNT_ID.
Se DRY_RUN=true, so gera o video e nao publica.
"""
import os, sys, json, subprocess, textwrap
from pathlib import Path

def gerar_video():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception as e:
        print(f"Pillow nao disponivel: {e}")
        return None
    os.makedirs("reels", exist_ok=True)
    roteiro = {"tema": "Rotina simples para um dia produtivo"}
    if Path("reels/roteiro.json").exists():
        try:
            roteiro = json.loads(Path("reels/roteiro.json").read_text(encoding="utf-8"))
        except Exception:
            pass
    tema = roteiro.get("tema", "Rotina simples")
    # Imagem 1080x1920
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
    d.text((80, y+40), "Fabrica de Produtos Digitais", font=font_small, fill=(255, 209, 102))
    d.text((80, 1750), "Marca humana FPD", font=font_small, fill=(180, 180, 180))
    img_path = "reels/capa.png"
    img.save(img_path)
    # Video 10s a partir da imagem com ffmpeg
    video = "reels/reel.mp4"
    try:
        subprocess.run(["ffmpeg","-y","-loop","1","-i",img_path,"-t","10","-vf","scale=1080:1920","-pix_fmt","yuv420p",video], check=True, capture_output=True)
        print(f"Video gerado: {video}")
        return video
    except Exception as e:
        print(f"ffmpeg falhou, usando imagem como fallback: {e}")
        return img_path

def publicar(video_path):
    import requests
    token = os.environ.get("META_LONG_LIVED_TOKEN","")
    page_id = os.environ.get("FB_PAGE_ID","")
    ig_id = os.environ.get("INSTAGRAM_ACCOUNT_ID","")
    dry = os.environ.get("REELS_DRY_RUN","false").lower() == "true"
    if dry or not token:
        print(f"DRY_RUN ou sem token - nao publica. Video em: {video_path}")
        Path("reels/legenda.txt").write_text("Rotina simples para um dia produtivo. Marca humana FPD", encoding="utf-8")
        return True
    # Publica no Facebook como Reels (video)
    try:
        # 1. Inicia upload no Facebook
        print("Publicando no Facebook...")
        r = requests.post(f"https://graph.facebook.com/v21.0/{page_id}/videos",
            data={"access_token": token, "description": "Rotina simples para um dia produtivo. Marca humana FPD"},
            files={"file": open(video_path,"rb")} if video_path.endswith(".mp4") else {}, timeout=120)
        print(f"Facebook status: {r.status_code} {r.text[:300]}")
    except Exception as e:
        print(f"Falha Facebook (continue): {e}")
    # Instagram: precisa de video_url publica - sem URL publica, deixa so Artifact + Facebook
    print("Instagram: sem video_url publica, Reel fica no Artifact para postar manual se precisar.")
    return True

def main():
    args = sys.argv[1:]
    print(f"Run ARGS={' '.join(args)}")
    video = gerar_video()
    if not video:
        print("::error::Nao gerou video")
        sys.exit(1)
    ok = publicar(video)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
