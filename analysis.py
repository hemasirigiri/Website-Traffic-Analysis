import pandas as pd
d=pd.read_csv('data/traffic.csv',skiprows=1)
d.columns=['ch','dh','u','s','es','aet','espu','eps','er','ev']
d['t']=pd.to_datetime(d.dh.astype(str),format='%Y%m%d%H');d['time']=d.aet*d.s
ch=d.groupby('ch')[['u','s','es','ev','time']].sum().sort_values('s',ascending=False)
rows=''.join(f"<tr><td>{n}</td><td>{r.s:,.0f}</td><td class=b><i style='width:{r.s/ch.s.max()*100:.1f}%'></i>{r.s/d.s.sum()*100:.1f}%</td><td>{r.es/r.s*100:.1f}%</td><td>{100-r.es/r.s*100:.1f}%</td><td>{r.time/r.s:.0f}s</td><td>{r.ev/r.s:.2f}</td></tr>" for n,r in ch.iterrows())
def bars(series,labels,show):
    m=series.max()
    return "<div class=c>"+''.join(f"<div title='{l}: {v:,.0f} sessions'><i style='height:{v/m*100:.1f}%'></i><small>{l if k%show==0 else '&nbsp;'}</small></div>" for k,(l,v) in enumerate(zip(labels,series)))+"</div>"
day=d.groupby(d.t.dt.date).s.sum();hr=d.groupby(d.t.dt.hour).s.sum()
k=''.join(f"<div><b>{v}</b><span>{l}</span></div>" for v,l in [("162,895","Sessions"),("55.3%","Engagement rate"),("44.7%","Bounce rate"),("58s","Engaged time per session"),("4.73","Events per session")])
html=f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1, viewport-fit=cover"><title>Website traffic, 6 Apr – 3 May 2024</title>
<meta name="claude:search" content="Website traffic analytics dashboard from a GA4 channel export. Shows sessions, engagement, bounce rate, traffic sources and daily and hourly trends.">
<style>
:root{{--bg:#f3f6f7;--card:#fff;--ink:#14272e;--mut:#56707a;--line:#d5dfe2;--acc:#0e7c86;color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}
@media(prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#0f1b20;--card:#17272e;--ink:#e6eff1;--mut:#9ab1b9;--line:#2b414a;--acc:#4cc3cc;color-scheme:dark}}}}
:root[data-theme=dark]{{--bg:#0f1b20;--card:#17272e;--ink:#e6eff1;--mut:#9ab1b9;--line:#2b414a;--acc:#4cc3cc;color-scheme:dark}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}}main{{max-width:960px;margin:auto;padding:24px 16px}}
h1{{margin:0;font-size:26px}}h2{{font-size:17px;margin:0 0 12px}}p{{color:var(--mut);margin:4px 0 16px}}
section{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:16px;margin-bottom:14px;overflow-x:auto}}
.k{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px}}.k b{{display:block;font-size:26px;color:var(--acc)}}.k span{{color:var(--mut)}}
table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;white-space:nowrap}}th,td{{text-align:right;padding:7px 8px;border-bottom:1px solid var(--line)}}th:first-child,td:first-child{{text-align:left}}
.b{{position:relative;min-width:110px}}.b i{{position:absolute;left:0;top:8px;bottom:8px;background:var(--acc);opacity:.25}}
.c{{display:flex;gap:2px;height:150px;margin-bottom:22px}}.c>div{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:100%;position:relative}}.c i{{background:var(--acc);display:block}}.c small{{position:absolute;top:100%;color:var(--mut);font-size:11px;white-space:nowrap}}
li{{margin-bottom:6px}}
</style><main><h1>Website traffic</h1><p>6 April to 3 May 2024, by acquisition channel</p>
<section class=k>{k}</section>
<section><h2>Traffic sources</h2><table><tr><th>Channel<th>Sessions<th>Share<th>Engaged<th>Bounce<th>Time<th>Events</tr>{rows}</table></section>
<section><h2>Sessions per day</h2>{bars(day,[x.strftime('%d %b') for x in day.index],7)}</section>
<section><h2>Sessions by hour of day</h2>{bars(hr,[f'{h:02d}h' for h in hr.index],3)}</section>
<section><h2>What to do</h2><ul>
<li><b>Grow referral.</b> It has the best engagement among major channels (66.6%, 94s) on 19% of sessions.</li>
<li><b>Audit direct traffic.</b> It is 22.8% of sessions but bounces 53.6%. Check landing pages and add UTM tags to campaign links.</li>
<li><b>Improve social landing pages.</b> Organic Social is the biggest source (37.2%), so small engagement gains count most.</li>
<li><b>Fix tracking.</b> Unassigned sessions show only 0.7% engagement.</li>
<li><b>Check the midnight spike.</b> 00h has 8,148 sessions against 5,228 at 01h, with low engagement (47.3%).</li></ul></section>
<section><h2>Not covered by this data</h2><p style=margin:0>The export has no page, conversion or goal fields, so page performance and conversion rates cannot be measured. It also has no pages per session; events per session is shown instead. No paid channel appears. Bounce rate is calculated as 100% minus engagement rate. Engagement time and rates are weighted by sessions.</p></section></main>"""
open('index.html','w').write(html)
