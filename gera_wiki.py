#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gera_wiki.py - le estrutura.txt e monta as paginas da wiki.
    python3 gera_wiki.py           -> dry-run, so imprime o manifesto
    python3 gera_wiki.py --write   -> grava os arquivos
"""
import os, re, sys, unicodedata

ESTRUTURA = "estrutura.txt"
TITULO_HOME = "Wiki de Engenharia"
RODAPE = "Wiki de Engenharia - documentacao interna do time"

# prefixo curto por secao de nivel 1
CODIGOS = {
    "Onboarding": "Onboarding",
    "Metodologia ágil": "Agil",
    "Processos de desenvolvimento": "Dev",
    "Rastreabilidade de requisitos": "Rastreabilidade",
}

def slug(txt, maxlen=60):
    txt = unicodedata.normalize("NFKD", txt)
    txt = "".join(c for c in txt if not unicodedata.combining(c))
    txt = txt.replace("↔", " ")
    txt = re.sub(r"[^A-Za-z0-9]+", "-", txt)
    txt = re.sub(r"-{2,}", "-", txt).strip("-")
    return txt[:maxlen].strip("-")

def parse(caminho):
    nos = []
    with open(caminho, encoding="utf-8") as f:
        for n, linha in enumerate(f, 1):
            bruta = linha.rstrip("\n")
            if not bruta.strip():
                continue
            if bruta.strip().startswith("```"):
                continue
            head = re.match(r"^[\t ]*", bruta).group(0)
            head = head.replace("    ", "\t")
            if " " in head:
                print(f"AVISO linha {n}: indentacao mista, normalizada", file=sys.stderr)
                head = head.replace(" ", "")
            nivel = head.count("\t")
            nome = re.sub(r"\s*\*$", "", bruta.strip())
            nos.append({"nivel": nivel, "nome": nome, "linha": n})
    return nos

def montar(nos):
    pilha = {}
    for no in nos:
        nv = no["nivel"]
        pilha[nv] = no
        no["pai"] = pilha.get(nv - 1)
        secao = pilha.get(1)
        if nv == 0:
            no["arquivo"] = "Home.md"
        elif nv == 1:
            no["arquivo"] = slug(no["nome"]) + ".md"
        else:
            cod = CODIGOS.get(secao["nome"], slug(secao["nome"], 20))
            no["arquivo"] = f"{cod}-{slug(no['nome'])}.md"
        no["pagina"] = no["arquivo"][:-3]
    return nos

def checar_colisao(nos):
    visto = {}
    erro = False
    for no in nos:
        visto.setdefault(no["arquivo"], []).append(no["nome"])
    for arq, nomes in visto.items():
        if len(nomes) > 1:
            print(f"COLISAO: {arq} <- {nomes}", file=sys.stderr)
            erro = True
    return erro

def stub(no):
    trilha = []
    p = no["pai"]
    while p:
        trilha.insert(0, p["nome"])
        p = p["pai"]
    linhas = [f"# {no['nome']}", "", "> Pagina em construcao.", "",
              f"<!-- TODO: escrever. Trilha: {' > '.join(trilha) or 'raiz'} -->", "", "---", ""]
    if no["pai"]:
        linhas.append(f"[[Voltar: {no['pai']['nome']}|{no['pai']['pagina']}]] | [[Inicio|Home]]")
    return "\n".join(linhas) + "\n"

def sidebar(nos):
    out = [f"### {TITULO_HOME}", ""]
    for no in nos:
        if no["nivel"] == 0:
            out.append(f"- [[Inicio|Home]]")
            continue
        ident = "  " * no["nivel"]
        out.append(f"{ident}- [[{no['nome']}|{no['pagina']}]]")
    return "\n".join(out) + "\n"

def home(nos):
    out = [f"# {TITULO_HOME}", "",
           "Indice geral. Use a barra lateral para navegar.", ""]
    for no in nos:
        if no["nivel"] == 1:
            out += ["", f"## [[{no['nome']}|{no['pagina']}]]", ""]
        elif no["nivel"] == 2:
            out.append(f"- [[{no['nome']}|{no['pagina']}]]")
    return "\n".join(out) + "\n"

def main():
    write = "--write" in sys.argv
    nos = montar(parse(ESTRUTURA))
    if checar_colisao(nos):
        print("\nAbortado por colisao de nome.", file=sys.stderr)
        sys.exit(1)
    print(f"{'NIVEL':<6}{'ARQUIVO':<62}TITULO")
    for no in nos:
        print(f"{no['nivel']:<6}{no['arquivo']:<62}{no['nome']}")
    print(f"\nTotal: {len(nos)} paginas")
    if not write:
        print("\nDry-run. Nada foi gravado. Rode com --write para gerar.")
        return
    for no in nos:
        if no["arquivo"] == "Home.md":
            continue
        if os.path.exists(no["arquivo"]):
            print(f"PULADO (ja existe): {no['arquivo']}")
            continue
        with open(no["arquivo"], "w", encoding="utf-8") as f:
            f.write(stub(no))
    with open("_Sidebar.md", "w", encoding="utf-8") as f:
        f.write(sidebar(nos))
    with open("_Footer.md", "w", encoding="utf-8") as f:
        f.write(f"---\n{RODAPE}\n")
    with open("Home.md", "w", encoding="utf-8") as f:
        f.write(home(nos))
    print("\nGravado.")

if __name__ == "__main__":
    main()
