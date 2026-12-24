import re,glob,base64
src=open('gen3.py').read();exec(src[:src.index("\nPE=[(")])
exec(open('look2.py').read().split('with sync')[0].replace('import sys','import sys as _s').replace('sys.argv','["",""]').replace('_s,re','_s,re'))
inv={v:k for k,v in ID.items()};T='/tmp/claude-tool-results/612aabe7-0802-5395-a4a9-a4494d9fad6f/'
def im(m):return 'data:image/jpeg;base64,'+base64.b64encode(open(f'img/{inv[m[1]]}.jpg','rb').read()).decode()
body=''
for k in range(1,9):
    s=re.search(r'</helmet>(.*)</x-dc>',open(f'project/Manual{k}.dc.html').read(),re.S)[1];body+=re.sub(r'/_blob/([a-f0-9]+)',im,s)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':794,'height':1123})
    g.set_content(f'<html lang="pt-BR"><title>O Cujo, livro de regras</title><style>{css}@page{{size:794px 1123px;margin:0}}body{{margin:0;-webkit-print-color-adjust:exact}}</style>'+body);g.evaluate('document.fonts.ready');g.wait_for_timeout(800)
    # ORFAS: sem palavra sozinha na última linha, e o número junto da palavra
    g.evaluate(r"""()=>{const col=t=>{for(let k=0;k<3;k++){const m=/^([\s\S]*\S)[ \n]+(\S+)\s*$/.exec(t);if(!m||(k&&m[2].length>=(k>1?6:9)))break;t=m[1]+'\u00a0'+m[2]}return t};
     document.querySelectorAll('p,li,td').forEach(e=>{const w=document.createTreeWalker(e,4),n=[];while(w.nextNode())if(w.currentNode.data.trim())n.push(w.currentNode);n.forEach(x=>x.data=x.data.replace(/(^|[\s(])(\d+) (?=[a-zà-ú])/g,'$1$2\u00a0'));const u=n.pop();if(u&&u.data.trim().includes(' '))u.data=col(u.data)})}""")
    print('estoura',g.evaluate("[...document.querySelectorAll('body>*')].map(e=>[e.scrollHeight,e.clientHeight].join('/'))"))
    g.pdf(path='O Cujo - livro de regras.pdf',width='794px',height='1123px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
