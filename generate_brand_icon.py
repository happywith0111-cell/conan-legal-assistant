from PIL import Image, ImageDraw
from pathlib import Path

def render(size):
    scale = size / 128
    im = Image.new("RGBA", (size, size), (17, 24, 39, 255))
    d = ImageDraw.Draw(im)
    m = int(4*scale)
    d.rounded_rectangle((m,m,size-m,size-m), radius=int(30*scale), fill=(118,82,232,255))
    white=(255,255,255,255)
    w=max(2,int(4*scale))
    def line(points):
        d.line([(int(x*scale),int(y*scale)) for x,y in points],fill=white,width=w,joint="curve")
    line([(64,27),(64,96)])
    line([(43,99),(85,99)])
    line([(28,42),(100,42)])
    line([(64,25),(58,32),(70,32),(64,25)])
    line([(28,42),(14,73),(42,73),(28,42)])
    line([(100,42),(86,73),(114,73),(100,42)])
    line([(14,73),(42,73)])
    line([(86,73),(114,73)])
    d.arc((13*scale,61*scale,43*scale,86*scale),0,180,fill=white,width=w)
    d.arc((85*scale,61*scale,115*scale,86*scale),0,180,fill=white,width=w)
    return im

base=Path(__file__).resolve().parent
render(256).save(base/"conan_app_icon.png")
render(256).save(base/"conan_app_icon.ico",format="ICO",sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
print("Generated purple Conan scales icon (PNG + ICO)")
