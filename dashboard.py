import pandas as pd, os
from playwright.sync_api import sync_playwright
d=pd.read_csv('data/traffic.csv',skiprows=1)
d.columns=['ch','dh','u','s','es','aet','espu','eps','er','ev']
t=pd.to_datetime(d.dh.astype(str),format='%Y%m%d%H');d['time']=d.aet*d.s
B,Y,R,G='#35d0f5','#ffd166','#ff7a72','#8fe89a'
c=d.groupby('ch')[['s','es','ev','time']].sum().sort_values('s',ascending=False)
main=c.head(4)
def card(x,y,w,h,title,body):
    return f"<div style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'><h2>{title}</h2>{body}</div>"
def line(v,labels,color,fmt):
    lo,hi=min(v),max(v);n=len(v)
    p=[(22+i*350/(n-1),118-(a-lo)/(hi-lo)*90) for i,a in enumerate(v)]
    s=f"<polyline fill='none' stroke='{color}' stroke-width='2.5' points='{' '.join(f'{x},{y}' for x,y in p)}'/>"
    s+=''.join(f"<circle cx='{x}' cy='{y}' r='3' fill='{color}'/>" for x,y in p)
    s+=''.join(f"<text x='{p[i][0]}' y='140' text-anchor='middle'>{l}</text>" for i,l in labels.items())
    s+=f"<text x='394' y='12' text-anchor='end'>low {fmt(lo)}, high {fmt(hi)}</text>"
    return f"<svg width='396' height='146'>{s}</svg>"
def hbars(rows,color):
    m=max(r[1] for r in rows)
    return ''.join(f"<p><span>{n}</span><i><u style='width:{v/m*100}%;background:{color}'></u></i><b>{l}</b></p>" for n,v,l in rows)
k=[('Sessions',f'{d.s.sum():,}'),('Engaged sessions',f'{d.es.sum():,}'),('Engagement rate',f'{d.es.sum()/d.s.sum():.1%}'),('Bounce rate',f'{1-d.es.sum()/d.s.sum():.1%}'),('Time per session',f'{d.time.sum()/d.s.sum():.0f}s'),('Events per session',f'{d.ev.sum()/d.s.sum():.2f}')]
h="".join(card(10+i*212,60,200,75,l,f"<strong>{v}</strong>") for i,(l,v) in enumerate(k))
day=d.groupby(t.dt.date)[['s','es']].sum()
dl={i:day.index[i].strftime('%d %b') for i in (0,7,14,21,27)}
wk=d.s.groupby((t-pd.Timestamp('2024-04-06')).dt.days//7).sum()
h+=card(10,145,412,180,'Daily sessions',line(list(day.s),dl,B,lambda a:f'{a:,.0f}'))
h+=card(434,145,412,180,'Daily engagement rate',line(list(day.es/day.s*100),dl,Y,lambda a:f'{a:.1f}%'))
h+=card(858,145,412,180,'Weekly sessions',line(list(wk),{0:'6 Apr',1:'13 Apr',2:'20 Apr',3:'27 Apr'},G,lambda a:f'{a:,.0f}'))
m=main.s.max()
h+=card(10,335,412,180,'Channel: sessions (blue), engaged (yellow)',''.join(f"<em>{n}: {r.s:,.0f} / {r.es:,.0f}</em><u style='width:{r.s/m*100}%;height:7px;background:{B}'></u><u style='width:{r.es/m*100}%;height:7px;background:{Y}'></u>" for n,r in main.iterrows()))
tm=main.time/main.s
h+=card(434,335,412,180,'Engaged time per session',"<div class=g>"+hbars([(n,v,f'{v:.0f}s') for n,v in tm.sort_values(ascending=False).items()],G)+"</div>")
parts=[(n,r.s,col) for (n,r),col in zip(main.iterrows(),[B,Y,R,G])]+[('Other',c.s.iloc[4:].sum(),'#b9a6ff')]
off=0;don='';leg=''
for j,(n,v,col) in enumerate(parts):
    q=v/c.s.sum()*100
    don+=f"<circle cx='65' cy='65' r='50' fill='none' stroke='{col}' stroke-width='25' stroke-dasharray='{q*3.14159} {314.159-q*3.14159}' stroke-dashoffset='{-off*3.14159}' transform='rotate(-90 65 65)'/>";off+=q
    leg+=f"<rect x='150' y='{15+j*23}' width='11' height='11' fill='{col}'/><text x='168' y='{25+j*23}'>{n}: {v:,.0f} ({q:.1f}%)</text>"
h+=card(858,335,412,180,'Sessions by channel',f"<svg width='390' height='135'>{don}{leg}</svg>")
hr=d.groupby(t.dt.hour).s.sum()
h+=card(10,525,412,185,'Sessions by hour of day',"<svg width='396' height='148'>"+''.join(f"<rect x='{i*16.4}' y='{125-v/hr.max()*115}' width='13' height='{v/hr.max()*115}' fill='{B}'/>"+(f"<text x='{i*16.4}' y='142'>{i:02d}h</text>" if i%3==0 else '') for i,v in hr.items())+"</svg>")
wd=d.s.groupby(t.dt.day_name()).sum()
h+=card(434,525,412,185,'Sessions by weekday (4 weeks)',hbars([(n,wd[n],f'{wd[n]:,}') for n in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']],B))
br=((1-main.es/main.s)*100).sort_values(ascending=False)
h+=card(858,525,412,185,'Bounce rate by channel',"<div class=g>"+hbars([(n,v,f'{v:.1f}%') for n,v in br.items()],R)+"</div>")
css="""body{margin:0;width:1280px;height:720px;position:relative;color:#fff;font:12px Inter,Arial,sans-serif;background:linear-gradient(135deg,#2bd4fb,#0a5aa8 35%,#002a63)}
h1{position:absolute;left:12px;top:12px;margin:0;font-size:23px}aside{position:absolute;right:12px;top:22px;font-size:14px}
div{position:absolute;box-sizing:border-box;background:rgba(0,28,68,.68);border-radius:8px;padding:8px;overflow:hidden}
.g{position:static;background:none;padding:6px 0}.g p{margin:12px 0}
h2{font-size:13px;margin:0 0 4px}div:nth-of-type(-n+6) h2{font-weight:400;font-size:12px}strong{font-size:25px}
p{display:flex;align-items:center;gap:8px;margin:5px 0;font-size:11px}p span{width:90px}p i{flex:1;height:9px}p i u{height:9px}p b{width:55px;text-align:right;font-weight:400}
u{display:block;text-decoration:none}em{display:block;font-style:normal;margin-top:3px}text{fill:#fff;font-size:11px}"""
page=f"<meta charset=utf-8><style>{css}</style><h1>Website Traffic Dashboard</h1><aside>6 April to 3 May 2024</aside>{h}"
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=2)
    g.set_content(page);g.screenshot(path='dashboard.png');b.close()
