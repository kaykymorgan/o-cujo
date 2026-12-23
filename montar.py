"""Junta os arquivos de src/ em site/index.html. Uso: python3 montar.py"""
from pathlib import Path

raiz = Path(__file__).parent
src = raiz / "src"
ler = lambda nome: (src / nome).read_text(encoding="utf-8")

html = ler("page.html").replace("/*ENGINE*/", ler("engine.js")).replace("/*NET*/", ler("net.js"))
(raiz / "site" / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("site/index.html atualizado")
