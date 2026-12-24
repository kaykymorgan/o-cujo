def ler(nome):
    with open(nome,encoding="utf-8",newline="\n") as f:return f.read()
p=ler('page.html').replace('/*ENGINE*/',ler('engine.js')).replace('/*NET*/',ler('net.js'))
with open('index.html','w',encoding="utf-8",newline="\n") as f:f.write(p)
