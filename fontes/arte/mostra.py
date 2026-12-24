import sys;from PIL import Image
P=sys.argv[1:];W=470;c=4;Z=Image.new('RGB',(W*c,-(-len(P)//c)*W))
for i,p in enumerate(P):m=Image.open(f'img/{p}.jpg').convert('RGB').crop((40,0,674,634)).resize((W,W));Z.paste(m,(i%c*W,i//c*W))
Z.save('/tmp/A.png')
