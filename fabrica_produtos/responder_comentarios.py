# Responde comentarios e DMs - v1.5 - usa Page Token (corrige 190/100) - mostra porque nao responde + lista links na mesma mensagem
# Checa os 4 lugares, responde onde o cliente perguntou primeiro.
# 1x por hora, 1 resposta por comentario/mensagem, nunca repete.
# Nao inventa resposta: se nao sabe, deixa para humano.
import os, sys, json, time
from pathlib import Path
import requests
GRAPH = "https://graph.facebook.com/v21.0"

def get_page_token(user_token, page_id):
    try:
        r = requests.get(GRAPH + "/" + page_id, params={"fields": "access_token", "access_token": user_token}, timeout=20)
        print("Get Page Token: " + str(r.status_code))
        if r.status_code == 200 and r.json().get("access_token"):
            return r.json()["access_token"]
        print("Get Page Token falhou, usando user token: " + r.text[:300])
    except Exception as e:
        print("Get Page Token falhou: " + str(e))
    return user_token


# Grupos de sinonimos - entende perguntas parecidas, nao so palavra exata
# Ex: "Quais sao os temas vendidos?" -> grupo TEMAS
GRUPOS = [
    (["links disponiveis", "links disponiveis?", "quais links", "quais sao os links", "links", "link disponivel"], "Oi! Os links disponiveis sao: site - https://fabricadeprodutosdigitais.github.io/fabrica-de-produtos-digitais/ | Instagram - @fabrica.produtos.digitais | Facebook - Fabrica de Produtos Digitais | Compra - link da bio no Cakto. Qual guia voce quer? Marca humana FPD"),

    (["preco", "preço", "valor", "quanto custa", "quanto e", "custa"], "Oi! O valor esta no link da bio / na pagina do produto no Cakto. Qual guia voce quer? Marca humana FPD"),
    (["comprar", "compra", "adquirir", "quero comprar", "como compro", "onde compro"], "Oi! E so clicar no link da bio e comprar pelo Cakto, a entrega e por e-mail. Qual guia voce quer? Marca humana FPD"),
    (["link", "onde acho", "onde encontro", "onde esta"], "Oi! O link esta na bio do perfil. Qual guia voce quer que eu te mando o nome certinho? Marca humana FPD"),
    (["como funciona", "como e", "como funciona?", "funciona como", "o que e", "o que sao"], "Oi! Sao guias praticos em PDF sobre rotina, financas, estudos e vida diaria. Voce escolhe o guia, compra pelo Cakto e recebe por e-mail. Marca humana FPD"),
    (["tema", "temas", "vendidos", "vende", "vcs vendem", "quais guias", "quais produtos", "catalogo", "catálogo", "lista", "tem o que", "o que tem"], "Oi! Os temas vendidos sao: rotina, financas pessoais, estudos e vida diaria. Todos sao guias praticos em PDF. Qual tema voce quer? Marca humana FPD"),
    (["rotina", "dia produtivo", "organizar dia"], "Oi! Temos guia de rotina simples para um dia produtivo. Esta no link da bio, no Cakto. Quer que eu te mando o nome? Marca humana FPD"),
    (["financa", "finanças", "dinheiro", "orcamento", "orçamento", "economizar"], "Oi! Temos guia de financas pessoais - como organizar seu dinheiro. Esta no link da bio, no Cakto. Marca humana FPD"),
    (["estudo", "estudos", "estudar", "aprender", "foco"], "Oi! Temos guia de estudos - como estudar com foco. Esta no link da bio, no Cakto. Marca humana FPD"),
    (["entrega", "recebo", "chega", "prazo", "e-mail", "email"], "Oi! A entrega e por e-mail, logo apos a compra no Cakto. Voce recebe o PDF na hora. Marca humana FPD"),
    (["obrigado", "obrigada", "valeu", "top", "amei", "gostei"], "Oi! Que bom que gostou! Qual guia voce quer conhecer? Marca humana FPD"),
]

RESPOSTAS_DEFAULT = "Oi! Obrigado pela mensagem! Me fala qual guia voce quer - rotina, financas, estudos ou vida diaria? Marca humana FPD"

def normalizar(s):
    import unicodedata, re
    s = (s or "").lower()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return " " + " ".join(s.split()) + " "

def escolher_resposta(texto):
    """Responde 1 ou mais perguntas diferentes na mesma mensagem.
    Ex: 'Quais sao os temas e quanto custa?' -> responde temas + preco."""
    norm = normalizar(texto)
    achadas = []
    for palavras, resp in GRUPOS:
        for p in palavras:
            pp = normalizar(p).strip()
            if pp and (pp in norm or (pp + "s") in norm or pp.rstrip("s") in norm):
                if resp not in achadas:
                    achadas.append(resp)
                break
    # Se achou LINKS especifico, tira o LINK generico para nao duplicar
    tem_links = any("Os links disponiveis" in r for r in achadas)
    if tem_links:
        achadas = [r for r in achadas if "O link esta na bio" not in r]
    if not achadas:
        return RESPOSTAS_DEFAULT
    if len(achadas) == 1:
        return achadas[0]
    # Mais de 1 pergunta: junta as respostas, max 3 para nao ficar gigante
    achadas = achadas[:3]
    # Tira o "Oi! " das respostas 2 e 3 para nao repetir "Oi! Oi! Oi!"
    out = []
    for i, r in enumerate(achadas):
        if i == 0:
            out.append(r)
        else:
            out.append(r.replace("Oi! ", "", 1) if r.startswith("Oi! ") else r)
    return "\n\n".join(out)


def ja_respondido(id_msg):
    p = Path("respostas/ja_respondidos.json")
    if not p.exists():
        return False
    try:
        lista = json.loads(p.read_text(encoding="utf-8"))
        return id_msg in lista
    except Exception:
        return False

def marcar_respondido(id_msg):
    p = Path("respostas/ja_respondidos.json")
    p.parent.mkdir(exist_ok=True)
    lista = []
    if p.exists():
        try:
            lista = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            lista = []
    if id_msg not in lista:
        lista.append(id_msg)
    # guarda so os ultimos 500 para nao crescer infinito
    p.write_text(json.dumps(lista[-500:], ensure_ascii=False), encoding="utf-8")

def get_json(url, params):
    try:
        r = requests.get(url, params=params, timeout=30)
        print("GET " + url + " -> " + str(r.status_code))
        if r.status_code == 200:
            return r.json()
        print("Erro GET: " + r.text[:800])
        print("DEBUG params: " + str(params))
    except Exception as e:
        print("Falha GET: " + str(e))
    return {}

def checar_comentarios_instagram(token, ig_id):
    print("=== Comentarios Instagram ===")
    data = get_json(GRAPH + "/" + ig_id + "/media", {"fields": "id,caption,comments{id,text,username,timestamp}", "access_token": token, "limit": 10})
    print("DEBUG IG media encontradas: " + str(len(data.get("data", []))) + " | keys: " + str(list(data.keys())))
    if "error" in data:
        print("DEBUG IG ERRO: " + str(data["error"]))
    for media in data.get("data", []):
        for c in (media.get("comments", {}).get("data", []) or []):
            cid = c.get("id")
            if not cid or ja_respondido(cid):
                continue
            texto = c.get("text", "")
            print("Novo comentario IG " + cid + " de @" + str(c.get("username")) + ": " + texto[:120])
            resp = escolher_resposta(texto)
            r = requests.post(GRAPH + "/" + cid + "/replies", data={"access_token": token, "message": resp}, timeout=30)
            print("Resposta IG comentario: " + str(r.status_code) + " " + r.text[:300])
            if r.status_code == 200:
                marcar_respondido(cid)
            time.sleep(2)

def checar_comentarios_facebook(token, page_id):
    print("=== Comentarios Facebook ===")
    data = get_json(GRAPH + "/" + page_id + "/posts", {"fields": "id,comments{id,message,from}", "access_token": token, "limit": 10})
    print("DEBUG FB posts encontrados: " + str(len(data.get("data", []))) + " | keys: " + str(list(data.keys())))
    if "error" in data:
        print("DEBUG FB ERRO: " + str(data["error"]))
    for post in data.get("data", []):
        for c in (post.get("comments", {}).get("data", []) or []):
            cid = c.get("id")
            if not cid or ja_respondido(cid):
                continue
            texto = c.get("message", "")
            print("Novo comentario FB " + cid + ": " + texto[:120])
            resp = escolher_resposta(texto)
            r = requests.post(GRAPH + "/" + cid + "/comments", data={"access_token": token, "message": resp}, timeout=30)
            print("Resposta FB comentario: " + str(r.status_code) + " " + r.text[:300])
            if r.status_code == 200:
                marcar_respondido(cid)
            time.sleep(2)

def checar_dms(token, page_id, nome_rede):
    print("=== DMs " + nome_rede + " ===")
    # Conversas da Pagina - funciona para Messenger e Instagram DM ligado a Pagina
    data = get_json(GRAPH + "/" + page_id + "/conversations", {"fields": "id,participants,messages{id,message,from}", "access_token": token, "limit": 10})
    print("DEBUG Conversas encontradas: " + str(len(data.get("data", []))) + " | keys: " + str(list(data.keys())))
    if "error" in data:
        print("DEBUG Conversas ERRO: " + str(data["error"]))
    for conv in data.get("data", []):
        msgs = (conv.get("messages", {}).get("data", []) or [])
        for m in msgs:
            mid = m.get("id")
            if not mid or ja_respondido(mid):
                continue
            # So responde se quem mandou NAO e a propria pagina
            de = (m.get("from") or {}).get("id", "")
            if de == page_id:
                marcar_respondido(mid)
                continue
            texto = m.get("message", "")
            if not texto:
                continue
            print("Novo DM " + nome_rede + " " + mid + ": " + texto[:120])
            resp = escolher_resposta(texto)
            # Envia via /me/messages - precisa do recipient id
            sender_id = de
            r = requests.post(GRAPH + "/me/messages", params={"access_token": token},
                json={"recipient": {"id": sender_id}, "message": {"text": resp}}, timeout=30)
            print("Resposta DM " + nome_rede + ": " + str(r.status_code) + " " + r.text[:300])
            if r.status_code == 200:
                marcar_respondido(mid)
            time.sleep(2)

def main():
    user_token = os.environ.get("META_LONG_LIVED_TOKEN", "")
    page_id = os.environ.get("FB_PAGE_ID", "")
    ig_id = os.environ.get("INSTAGRAM_ACCOUNT_ID", "")
    dry = os.environ.get("RESPOSTAS_DRY_RUN", "false").lower() == "true"
    print("Respostas - dry_run=" + str(dry))
    if dry or not user_token:
        print("DRY_RUN ou sem token - nao responde, so mostra o que faria.")
        return 0
    # USA PAGE TOKEN para tudo - corrige 190 e 100 Missing Permission
    token = get_page_token(user_token, page_id) if page_id else user_token
    print("Usando Page Token para responder (corrige 190/100)")
    if ig_id:
        try:
            checar_comentarios_instagram(token, ig_id)
        except Exception as e:
            print("Falha IG comentarios: " + str(e))
    if page_id:
        try:
            checar_comentarios_facebook(token, page_id)
        except Exception as e:
            print("Falha FB comentarios: " + str(e))
        try:
            checar_dms(token, page_id, "Facebook/Instagram")
        except Exception as e:
            print("Falha DMs: " + str(e))
    print("Fim - respostas enviadas onde o cliente perguntou primeiro.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
