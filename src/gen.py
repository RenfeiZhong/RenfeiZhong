import base64,os,random
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # run from anywhere
random.seed(7)
FONT="font-family:Times,'Times New Roman',serif;fill:#f6efe1;stroke:#f6efe1;stroke-linejoin:round"
def stars(n,w,ymax):
    o=[]
    for _ in range(n):
        x=random.uniform(10,w-10); y=random.uniform(6,ymax); r=random.uniform(.9,2.1)
        d=random.uniform(1.6,4.5); b=random.uniform(0,4)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff8e8" opacity=".15"><animate attributeName="opacity" values=".1;1;.1" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')
    return "\n".join(o)
def meteor(x,y,dx,dy,dur,begin,L=150):
    import math
    a=math.degrees(math.atan2(dy,dx))
    return f'''<g opacity="0"><line x1="{-L}" y1="0" x2="0" y2="0" stroke="url(#m)" stroke-width="2.2" stroke-linecap="round" transform="rotate({a:.1f})"/>
<animateTransform attributeName="transform" type="translate" values="{x},{y};{x+dx},{y+dy};{x+dx},{y+dy}" keyTimes="0;.11;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.02;.08;.11;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>'''
DEFS='<linearGradient id="m" gradientUnits="userSpaceOnUse" x1="-150" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff8e8"/></linearGradient>'
def b64(f): return base64.b64encode(open(f,"rb").read()).decode()
def arc(dy,c=0.51442,s=0.01781,H=1502.6,y0=-401.3):
    y=lambda u:y0+H*(c+s*u*u)-dy
    return f"M0 {y(-1):.1f} Q600 {2*y(0)-(y(-1)+y(1))/2:.1f} 1200 {y(1):.1f}"
banner=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 480" width="1200" height="480">
<defs>{DEFS}<path id="a" d="{arc(190)}"/><path id="b" d="{arc(128)}"/></defs>
<image href="data:image/jpeg;base64,{b64("bg-banner.jpg")}" width="1200" height="480"/>
{stars(46,1200,330)}
{meteor(60,30,300,125,9,1.5)}
{meteor(800,15,330,140,13,6)}
{meteor(300,10,220,60,17,11,110)}
<text style="{FONT};font-size:66px;stroke-width:.8px" text-anchor="middle"><textPath href="#a" xlink:href="#a" startOffset="50%">hi, i’m renfei.</textPath></text>
<text style="{FONT};font-size:30px;stroke-width:.4px;letter-spacing:.05em" text-anchor="middle"><textPath href="#b" xlink:href="#b" startOffset="50%">i build agents and sites.</textPath></text>
</svg>'''
open("../assets/banner.svg","w").write(banner)
def col(x,n,u): return f'<text x="{x}" y="150" text-anchor="middle" style="{FONT};font-size:84px;stroke-width:.9px">{n}</text><text x="{x}" y="196" text-anchor="middle" style="{FONT};font-size:28px;stroke-width:.35px;letter-spacing:.06em">{u}</text>'
panel=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300">
<defs>{DEFS}</defs>
<image href="data:image/jpeg;base64,{b64("bg-panel.jpg")}" width="1200" height="300"/>
{stars(34,1200,290)}
{meteor(620,20,360,150,11,4,120)}
{meteor(120,40,320,140,16,9,110)}
{col(220,"1,229","contributions")}{col(600,"748","commits")}{col(980,"33","repos")}
<text x="600" y="258" text-anchor="middle" style="{FONT};font-size:22px;stroke-width:.25px;letter-spacing:.07em;opacity:.75">on github.</text>
</svg>'''
open("../assets/stats.svg","w").write(panel)
