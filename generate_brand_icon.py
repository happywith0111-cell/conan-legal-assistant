from PIL import Image, ImageDraw
from pathlib import Path

def render(size):
    scale=size/128
    im=Image.new("RGBA",(size,size),(11,18,32,255))
    d=ImageDraw.Draw(im)
    m=int(4*scale)
    d.rounded_rectangle((m,m,size-m,size-m),radius=int(28*scale),fill=(16,26,43,255),outline=(199,166,106,255),width=max(1,int(2*scale)))
    gold=(215,184,121,255)
    w=max(2,int(4*scale))
    def line(points):
        d.line([(int(x*scale),int(y*scale)) for x,y in points],fill=gold,width=w,joint="curve")
    line([(64,25),(64,96)])
    line([(43,99),(85,99)])
    line([(24,41),(104,41)])
    line([(64,20),(57,29),(71,29),(64,20)])
    line([(24,41),(10,75),(38,75),(24,41)])
    line([(104,41),(90,75),(118,75),(104,41)])
    d.arc((9*scale,61*scale,39*scale,88*scale),0,180,fill=gold,width=w)
    d.arc((89*scale,61*scale,119*scale,88*scale),0,180,fill=gold,width=w)
    return im

base=Path(__file__).resolve().parent
render(256).save(base/"conan_app_icon.png")
render(256).save(base/"conan_app_icon.ico",format="ICO",sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
print("Generated navy and champagne-gold Conan scales icon")
