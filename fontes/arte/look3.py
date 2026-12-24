import re
exec(open('look2.py').read().split('with sync')[0].replace('sys.argv','["",""]'))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':794,'height':1123});im=[];body=''
    for n in range(1,9):
        s=re.search(r'</helmet>(.*)</x-dc>',open(f'prev/Manual{n}.dc.html').read(),re.S)[1];body+=s
        g.set_content(f'<style>{css}body{{margin:0}}</style>'+s);g.evaluate('document.fonts.ready');g.wait_for_timeout(250)
        print(n,'fim do texto',g.evaluate("Math.round(Math.max(...[...document.querySelectorAll('p,li,span,b')].filter(e=>!/livro de regras$|^\\d$/.test(e.textContent)).map(e=>e.getBoundingClientRect().bottom)))"))
        g.screenshot(path='x.png');im.append(Image.open('x.png').convert('RGB'))
    for k in(0,4):
        o=Image.new('RGB',(3200,1123))
        for i,m in enumerate(im[k:k+4]):o.paste(m,(i*800,0))
        o.save(f'man{k//4}.png')
    g.set_content(f'<html lang="pt-BR"><title>O Cujo, livro de regras</title><style>{css}@page{{size:794px 1123px;margin:0}}body{{margin:0;-webkit-print-color-adjust:exact}}</style>'+body);g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    g.pdf(path='O Cujo - livro de regras.pdf',width='794px',height='1123px',print_background=True,margin=dict(top='0',bottom='0',left='0',right='0'))
