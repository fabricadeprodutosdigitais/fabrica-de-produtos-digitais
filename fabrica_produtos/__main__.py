"""Entry point minimo para produto.yml v5 - sem commit, sem Pages.
Comandos suportados: criar / verificar / status / reels / capas / definir-link
Todos geram Artifact, nenhum faz git push.
"""
import sys, os, json
def main():
    args = sys.argv[1:]
    acao = args[0] if args else "status"
    print(f"Acao fabrica_produtos: {acao} args={args}")
    os.makedirs("catalogo/pacotes", exist_ok=True)
    os.makedirs("docs/capas", exist_ok=True)
    if acao in ("criar","verificar","status","reels","capas","definir-link"):
        # Gera um pacote minimo para o Artifact / Cakto
        info = {"acao": acao, "nota": "Pacote minimo pos-limpeza. Suba o produto completo na Cakto com este arquivo."}
        open("catalogo/pacotes/pacote-minimo.json","w",encoding="utf-8").write(json.dumps(info, ensure_ascii=False, indent=2))
        print("Pacote minimo gerado em catalogo/pacotes/pacote-minimo.json")
        return 0
    print(f"Acao desconhecida: {acao}")
    return 0
if __name__ == "__main__":
    sys.exit(main())
