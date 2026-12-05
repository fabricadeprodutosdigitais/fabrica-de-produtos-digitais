"""Gera roteiro do Reels - comando: python -m fabrica_produtos reels"""
import os, json, random
TEMAS = [
    "Rotina da manha em 5 passos",
    "Como organizar suas financas em 10 minutos",
    "3 habitos para estudar todos os dias",
    "Como parar de procrastinar hoje",
    "Checklist simples para um dia produtivo",
    "Como economizar R$ 100 por mes sem sofrer",
    "Organize sua semana em 15 minutos",
]
def main():
    os.makedirs("reels", exist_ok=True)
    tema = random.choice(TEMAS)
    roteiro = {"tema": tema, "roteiro": f"{tema} - 1. Comece pequeno. 2. Facilite o primeiro passo. 3. Repita amanha."}
    open("reels/roteiro.json","w",encoding="utf-8").write(json.dumps(roteiro, ensure_ascii=False, indent=2))
    print(f"Roteiro: {tema}")
if __name__ == "__main__":
    main()
