"""Junta os arquivos de src/ em site/index.html. Uso: python montar.py"""
from pathlib import Path

raiz = Path(__file__).parent
src = raiz / "src"
ler = lambda nome: (src / nome).read_text(encoding="utf-8")

html = ler("page.html").replace("/*ENGINE*/", ler("engine.js")).replace("/*NET*/", ler("net.js"))
# as chaves salvas no navegador usam 'ocujot-', para não misturar com o que o jogo antigo guardou
html = html.replace("'ocujo-", "'ocujot-")
(raiz / "site" / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("site/index.html atualizado")
