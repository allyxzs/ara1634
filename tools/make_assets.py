#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACC="#4ade80"; ACC2="#f59e0b"; TITLE="ARA 1634 · Geology Rock Identifier"; BIG="84.3"; SUB="Specimen tray"
def font(sz,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(t=0.0):
    W,H=1200,750; img=Image.new("RGB",(W,H),(7,11,20)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H): d.line([(0,y),(W,y)],fill=(7+8*y//H,11+12*y//H,20+18*y//H))
    d.ellipse([-200,-240,420,300],fill=hx(ACC)+(48,)); d.ellipse([840,440,1380,920],fill=hx(ACC2)+(42,))
    d.rounded_rectangle([48,34,760,92],28,fill=(255,255,255,18),outline=(255,255,255,45))
    d.text((72,49),TITLE,font=font(25,True),fill=(238,244,255))
    for i,lab in enumerate(["EN","PT","ES"]):
        x=920+i*74; d.rounded_rectangle([x,34,x+62,92],28,fill=hx(ACC) if i==0 else (255,255,255,20))
        d.text((x+15,50),lab,font=font(20,True),fill=(10,14,24) if i==0 else (220,235,250))
    d.text((52,118),SUB,font=font(29,True),fill=(240,248,255))
    d.rounded_rectangle([48,176,730,692],30,fill=(255,255,255,15),outline=(255,255,255,48),width=2)
    a,b=hx(ACC),hx(ACC2)
    cols=[(148,163,184),a,b,(226,232,240),(120,113,108),(51,65,85),(251,191,36),(168,162,158)]
    for i,c in enumerate(cols):
        x=95+(i%4)*148; y=235+(i//4)*205
        d.rounded_rectangle([x,y,x+128,y+178],16,fill=(255,255,255,16),outline=(255,255,255,60),width=2)
        s=1+0.06*math.sin(t*6.28+i)
        d.polygon([(x+64,y+88-52*s),(x+104,y+88),(x+82,y+88+54*s),(x+38,y+88+50*s),(x+24,y+88-24*s)],fill=c)
    d.rounded_rectangle([762,176,1152,692],30,fill=(255,255,255,15),outline=(255,255,255,48),width=2)
    d.text((796,214),"DEMO",font=font(22,True),fill=a)
    d.text((796,258),BIG,font=font(58,True),fill=(255,255,255))
    for i in range(4):
        y=380+i*72; d.rounded_rectangle([796,y,1118,y+52],16,fill=(255,255,255,16))
        d.rounded_rectangle([796,y,796+int((120+i*55)*(0.8+0.2*math.sin(t*6.28+i))),y+52],16,fill=a+(190,) if i%2==0 else b+(190,))
    return img
if __name__=="__main__":
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i/12) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=120,loop=0)
    print("assets ok")
