import re,glob,base64
src=open('gen3.py').read();exec(src[:src.index("\nPE=[(")])
exec(open('look2.py').read().split('with sync')[0].replace('import sys','import sys as _s').replace('sys.argv','["",""]').replace('_s,re','_s,re'))
inv={v:k for k,v in ID.items()};T='/tmp/claude-tool-results/612aabe7-0802-5395-a4a9-a4494d9fad6f/'
def im(m):return 'data:image/jpeg;base64,'+base64.b64encode(open(f'img/{inv[m[1]]}.jpg','rb').read()).decode()
body=''
for k in ['Extensao','ExtCartas1','ExtVerso1','ExtCartas2','ExtVerso2']:
    s=re.search(r'</helmet>(.*)</x-dc>',open(f'project/{k}.dc.html').read(),re.S)[1];body+=re.sub(r'/_blob/([a-f0-9]+)',im,s)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':794,'height':1123})
    g.set_content(f'<html lang="pt-BR"><title>O Cujo, extensão</title><style>{css}@page{{size:794px 1123px;margin:0}}body{{margin:0;-webkit-print-color-adjust:exact}}</style>'+body);g.evaluate('document.fonts.ready');g.wait_for_timeout(800)
    g.pdf(path='O Cujo - extensao.pdf',width='794px',height='1123px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
