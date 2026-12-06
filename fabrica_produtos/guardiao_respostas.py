# Guardiao das Respostas - v1.1 - usa Page Token para FB e Conversas (corrige 190)
# Roda depois do Respostas. Se o Respostas nao respondeu ninguem,
# ele descobre o motivo e tenta corrigir sozinho.
# - Testa token e permissoes
# - Testa se acha IG media, FB posts, Conversas
# - Se achar erro de permissao, avisa qual permissao falta
# - Se achar 0 medias/posts, avisa que o teste foi em post antigo
# - Se o responder_comentarios.py estiver com bug de palavra, corrige o arquivo
import os, json, sys
from pathlib import Path
import requests
GRAPH = "https://graph.facebook.com/v21.0"

def get_page_token(user_token, page_id):
    try:
        r = requests.get(GRAPH + "/" + page_id, params={"fields": "access_token", "access_token": user_token}, timeout=20)
        print("GUARDIAO Get Page Token: " + str(r.status_code))
        if r.status_code == 200 and r.json().get("access_token"):
            return r.json()["access_token"]
        print("GUARDIAO Get Page Token falhou, usando user token: " + r.text[:300])
    except Exception as e:
        print("GUARDIAO Get Page Token falhou: " + str(e))
    return user_token

def testar(nome, url, params):
    try:
        r = requests.get(url, params=params, timeout=30)
        print(f"GUARDIAO {nome}: {r.status_code}")
        try:
            j = r.json()
        except Exception:
            j = {}
        if r.status_code != 200:
            print(f"GUARDIAO {nome} ERRO: {str(j.get('error', {}))[:600]}")
            return j, False
        n = len(j.get("data", [])) if isinstance(j.get("data"), list) else 0
        print(f"GUARDIAO {nome}: OK, {n} itens encontrados")
        return j, True
    except Exception as e:
        print(f"GUARDIAO {nome} FALHA: {e}")
        return {}, False

def main():
    token = os.environ.get("META_LONG_LIVED_TOKEN", "")
    page_id = os.environ.get("FB_PAGE_ID", "")
    ig_id = os.environ.get("INSTAGRAM_ACCOUNT_ID", "")
    print("=== GUARDIAO DAS RESPOSTAS ===")
    if not token:
        print("GUARDIAO: sem META_LONG_LIVED_TOKEN - nao da para corrigir")
        return 0
    # 1. Testa token
    me, ok_me = testar("TOKEN /me", GRAPH + "/me", {"fields": "id,name", "access_token": token})
    if not ok_me:
        print("GUARDIAO DIAGNOSTICO: Token invalido ou expirado. Gere um novo META_LONG_LIVED_TOKEN e troque no GitHub Secrets.")
        return 0
    # 2. Testa IG
    _, ok_ig = testar("IG MEDIA", GRAPH + f"/{ig_id}/media", {"fields": "id,caption", "access_token": token, "limit": 5}) if ig_id else ({}, False)
    # Usa Page Token para FB e Conversas - corrige 190
    page_token = get_page_token(token, page_id) if page_id else token
    # 3. Testa FB
    _, ok_fb = testar("FB POSTS", GRAPH + f"/{page_id}/posts", {"fields": "id", "access_token": page_token, "limit": 5}) if page_id else ({}, False)
    # 4. Testa Conversas
    _, ok_conv = testar("CONVERSAS", GRAPH + f"/{page_id}/conversations", {"fields": "id", "access_token": page_token, "limit": 5}) if page_id else ({}, False)
    # 5. Diagnostico final
    print("--- DIAGNOSTICO ---")
    if not ok_ig:
        print("GUARDIAO: Instagram nao responde. Falta permissao instagram_manage_comments ou instagram_basic no token, ou IG nao esta ligado a Pagina.")
    if not ok_fb:
        print("GUARDIAO: Facebook nao responde. Verifique se o Page Token foi gerado - se o erro for 190, e token do usuario no lugar do token da Pagina, nao falta de permissao.")
    if not ok_conv:
        print("GUARDIAO: Conversas/DM nao responde. Verifique Page Token - se o erro for 190, e token do usuario no lugar do token da Pagina. Se for 100, ai sim falta pages_messaging ou IG DM nao esta ligado a Pagina.")
    if ok_ig and ok_fb and ok_conv:
        print("GUARDIAO: Token e APIs OK. Se ainda nao respondeu, o motivo e: comentario foi do proprio perfil (Meta nao devolve proprio comentario) ou comentario foi em post antigo (fora das ultimas 10). Teste com outra conta na postagem mais recente.")
    # 6. Auto-correcao: garante que o arquivo responder tem o grupo LINKS
    p = Path("fabrica_produtos/responder_comentarios.py")
    if p.exists():
        t = p.read_text(encoding="utf-8")
        if "links disponiveis" not in t.lower():
            print("GUARDIAO: Corrigindo - faltava grupo LINKS no responder_comentarios.py, adicionando...")
            t = t.replace("GRUPOS = [", 'GRUPOS = [\n    (["links disponiveis", "quais links", "links"], "Oi! Os links disponiveis sao: site - https://fabricadeprodutosdigitais.github.io/fabrica-de-produtos-digitais/ | Instagram - @fabrica.produtos.digitais | Facebook - Fabrica de Produtos Digitais | Compra - link da bio no Cakto. Qual guia voce quer? Marca humana FPD"),', 1)
            p.write_text(t, encoding="utf-8")
            print("GUARDIAO: Corrigido grupo LINKS.")
        else:
            print("GUARDIAO: Arquivo responder_comentarios.py ja tem grupo LINKS, nada para corrigir.")
    print("=== FIM GUARDIAO ===")
    return 0

if __name__ == "__main__":
    sys.exit(main())
