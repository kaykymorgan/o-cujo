import base64,io,sys
sys.argv=['x']
from conceitos import FC,pg
from PIL import Image
IT=['Nova partida','Jogar online','Tutorial','Manual','Som']
def faz(arq,W,H,css,out):
    u=base64.b64encode(open(arq,'rb').read()).decode();pg.set_viewport_size({'width':W,'height':H})
    pg.set_content(f'''<style>{FC}*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;background:url(data:image/png;base64,{u});position:relative;font-family:amarante;color:#f0e2c8;overflow:hidden}}.v{{position:absolute;inset:0}}h1{{position:absolute;font-weight:400;line-height:.8;white-space:nowrap;word-spacing:-.12em;-webkit-text-stroke:.022em currentColor;text-shadow:0 4px 26px #000c}}h1 i{{display:block;height:5px;background:#c8372c;margin-top:.2em;clip-path:polygon(0 50%,8% 0,92% 0,100% 50%,92% 100%,8% 100%)}}ul{{position:absolute;list-style:none;padding:0;text-shadow:0 2px 14px #000}}li{{position:relative;color:#d3c1a6;-webkit-text-stroke:.012em currentColor}}li.s{{color:#fff3d6;font-size:1.26em}}li.s::before{{content:"";position:absolute;left:-.62em;top:.54em;width:.25em;height:.25em;background:#e2432f;transform:rotate(45deg)}}{css}</style><div class=v></div><h1>O CUJO<i></i></h1><ul>{"".join(f'<li class="{"s" if k==0 else ""}"><span>{t}</span></li>' for k,t in enumerate(IT))}</ul>''')
    pg.wait_for_timeout(400);im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');im.save(out,quality=92);return im
a=faz('/tmp/proc.png',1920,1080,'.v{background:linear-gradient(90deg,#08060aee 0,#08060ab8 22%,#08060a00 41%)}h1{left:112px;top:236px;font-size:176px}ul{left:152px;top:470px;font-size:49px;line-height:1.38}','/home/claude/out/menu no PC.jpg')
b=faz('/tmp/cel.png',1080,1920,'.v{background:linear-gradient(180deg,#08060acc 0,#08060a99 30%,#08060a00 50%)}h1{left:0;right:0;margin:auto;width:max-content;top:150px;font-size:250px}h1 i{height:7px}ul{left:0;right:0;top:470px;text-align:center;font-size:66px;line-height:1.36}li span{position:relative}li.s::before{left:auto;display:none}li.s span::before{content:"";position:absolute;left:-.6em;top:.42em;width:.25em;height:.25em;background:#e2432f;transform:rotate(45deg)}','/home/claude/out/menu no celular.jpg')
Z=Image.new('RGB',(1880,800));Z.paste(a.resize((1422,800)),(0,0));Z.paste(b.resize((450,800)),(1428,0));Z.save('/tmp/A.png')
