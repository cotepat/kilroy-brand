exec(open('gen.py').read().split("files={}")[0])
cur_kfp=open('/Users/patricecote/GitHub/KilroyFP/frontend/public/kilroy-fp.svg').read()
cur_kfp=re.sub(r'<!--.*?-->','',cur_kfp,flags=re.S).replace('width="32" height="32"','width="56" height="56" aria-hidden="true"')
cur_kfp=re.sub(r'<(path|circle|rect)([^>]*?)/>',r'<\1\2></\1>',cur_kfp)
cur_kgf='<svg aria-hidden="true" width="56" height="56" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#f5a524"></rect><text x="16" y="23" font-family="Geist, sans-serif" font-size="19" font-weight="800" fill="#1a1206" text-anchor="middle">K</text></svg>'
cur_ats=open('/Users/patricecote/GitHub/sp500/dashboard/frontend/public/favicon.svg').read()
cur_ats=re.sub(r'<!--.*?-->','',cur_ats,flags=re.S).replace('viewBox="0 0 32 32"','viewBox="0 0 32 32" width="56" height="56" aria-hidden="true"').replace('id="g"','id="atsg"').replace('url(#g)','url(#atsg)')
cur_ats=re.sub(r'<(path|polyline|stop)([^>]*?)/>',r'<\1\2></\1>',cur_ats)
def sw(c,n,dark_text=False):
    return f'<div style="display:flex;align-items:center;gap:8px"><span style="width:22px;height:22px;border-radius:6px;background:{c};box-shadow:inset 0 0 0 1px rgba(255,255,255,.13)"></span><span style="font-family:Geist Mono, monospace;font-size:12px;color:{DARK["soft"]}">{c}</span><span style="font-size:12px;color:{DARK["sec"]}">{n}</span></div>'
def card(name,app,logo,sws,notes):
    return f'''<div style="background:{DARK['surf']};border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:14px">{logo}<div><div style="font-size:18px;font-weight:600;letter-spacing:-.02em">{name}</div><div style="font-size:12px;color:{DARK['sec']}">{app}</div></div></div>
<div style="display:flex;flex-direction:column;gap:6px">{''.join(sws)}</div>
<div style="font-size:13px;line-height:1.5;color:{DARK['soft']}">{notes}</div></div>'''
cards=[card('Kilroy FP','React · shadcn · 3 looks (Graphite, Light, Navy)',cur_kfp,[sw('#0c0d0f','fond'),sw('#131518','surface'),sw('#5ea2ff','lien / actif'),sw('#f3f4f6','bouton principal')],
            'Geist dans le look Graphite (Plus Jakarta en Light, Manrope en Navy). Chaque couleur a un sens : bleu = cliquable, magenta = décision, teal = hypothèse, violet = assistant.'),
       card("Kilroy's guitar factory",'Vue · « Night shift » (décision 163)',cur_kgf,[sw('#0c0d0f','fond'),sw('#131518','surface'),sw('#f5a524','accent : ce qui agit'),sw('#e8e9eb','texte')],
            'Geist + Geist Mono pour les chiffres. Un seul accent, ambre. Son <span style="font-family:Geist Mono, monospace">docs/ui-style.md</span> se présente déjà comme « le look de toutes mes apps ».'),
       card('ATS','React · Mantine par défaut',cur_ats,[sw('#1a1b1e','fond Mantine'),sw('#228be6','bleu Mantine'),sw('#40c057','vert (gain)'),sw('#fa5252','rouge (perte)')],
            'Police système, palette Mantine, bouclier bleu en favicon. Le seul hors famille, normal : pas encore un produit.')]
def acc(p,role):
    k,name,desc,a,ai,la,lai=p
    return f'''<div style="display:flex;align-items:center;gap:14px;background:{DARK['muted']};border-radius:8px;padding:12px 14px">
<div style="display:flex;gap:6px"><span style="width:34px;height:34px;border-radius:8px;background:{a}"></span><span style="width:34px;height:34px;border-radius:8px;background:{la}"></span></div>
<div><div style="font-size:14px;font-weight:600">{name}</div><div style="font-size:12px;color:{DARK['sec']}">{role} · <span style="font-family:Geist Mono, monospace">{a} / {la}</span></div></div></div>'''
body=f'''<div style="width:1440px;box-sizing:border-box;padding:48px;background:{DARK['bg']};color:{DARK['ink']};font-family:Geist, system-ui, sans-serif;display:flex;flex-direction:column;gap:32px">
<div style="display:flex;flex-direction:column;gap:8px">
<div style="font-size:12px;color:{DARK['sec']}">Exploration 1 · décembre 2026</div>
<h1 style="margin:0;font-size:40px;font-weight:600;letter-spacing:-.025em">Kilroy : une famille de logiciels</h1>
<p style="margin:0;font-size:16px;line-height:1.5;color:{DARK['soft']};max-width:900px">KFP et KGF partagent déjà presque tout : le même fond graphite, les mêmes surfaces, Geist. Ce qui les distingue, c’est l’accent. Le système s’écrit à partir de ce qui existe, sans rien refaire : une base commune, un Kilroy qui regarde par-dessus chaque mur, et une question à trancher sur la couleur.</p>
</div>
<div>
<h2 style="margin:0 0 14px;font-size:20px;font-weight:600;letter-spacing:-.015em">Ce qui existe aujourd’hui</h2>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">{''.join(cards)}</div>
</div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px">
<div style="display:flex;flex-direction:column;gap:12px">
<h2 style="margin:0;font-size:20px;font-weight:600;letter-spacing:-.015em">Base commune</h2>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px">
{''.join(f'<div style="display:flex;flex-direction:column;gap:6px"><span style="height:48px;border-radius:8px;background:{c};box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)"></span><span style="font-size:11px;color:{DARK["sec"]}">{n}</span><span style="font-family:Geist Mono, monospace;font-size:11px;color:{DARK["soft"]}">{c}</span></div>' for c,n in [('#0c0d0f','fond'),('#131518','surface'),('#1a1d21','carte'),('#23272c','survol')])}
</div>
<div style="font-size:13px;line-height:1.5;color:{DARK['soft']}">Les valeurs du look sombre de KGF, identiques dans le Graphite de KFP. Clair : <span style="font-family:Geist Mono, monospace">#f4f4f2 / #ffffff</span>.</div>
</div>
<div style="display:flex;flex-direction:column;gap:12px">
<h2 style="margin:0;font-size:20px;font-weight:600;letter-spacing:-.015em">Une couleur par produit ?</h2>
<div style="font-size:13px;line-height:1.5;color:{DARK['soft']}">À trancher : <span style="font-family:Geist Mono, monospace">ui-style.md</span> dit « un seul accent, ambre » pour toutes les apps ; KFP fait déjà autrement. Proposition :</div>
{acc(PROD[0],'neutre : la tuile prend la couleur du texte')}
{acc(PROD[1],'ambre, déjà en place')}
{acc(PROD[2],'violet, proposé : loin du vert et du rouge')}
</div>
<div style="display:flex;flex-direction:column;gap:12px">
<h2 style="margin:0;font-size:20px;font-weight:600;letter-spacing:-.015em">Typographie</h2>
<div style="background:{DARK['muted']};border-radius:8px;padding:16px;display:flex;flex-direction:column;gap:6px">
<div style="font-size:26px;font-weight:600;letter-spacing:-.02em">Geist pour les mots</div>
<div style="font-family:Geist Mono, monospace;font-size:20px;color:{DARK['soft']}">1 234 567,89 $ · 648 mm</div>
<div style="font-size:12px;color:{DARK['sec']}">Geist Mono pour les chiffres, en chiffres tabulaires</div>
</div>
<div style="font-size:13px;line-height:1.5;color:{DARK['soft']}">Le logo est d’une seule couleur, dessiné en <span style="font-family:Geist Mono, monospace">currentColor</span> : il prend la couleur du texte ou celle du produit, dans chaque look.</div>
</div>
</div>
<div>
<h2 style="margin:0 0 14px;font-size:20px;font-weight:600;letter-spacing:-.015em">Quatre directions de logo</h2>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px">
{''.join(f'<a href="Dir-{d.upper()}.dc.html" style="text-decoration:none;color:{DARK["ink"]};background:{DARK["surf"]};border-radius:12px;padding:20px;display:flex;flex-direction:column;align-items:center;gap:14px"><div style="height:110px;display:flex;align-items:center">{wordmark(40,DARK["ink"]) if d=="d" else M(d,100,DARK["ink"])}</div><span style="font-size:15px;font-weight:600">{t}</span></a>' for d,t,*_ in DIRS)}
</div>
</div>
</div>
'''
open('project/Main.dc.html','w').write(HEAD.format(title='Kilroy, une famille de logiciels')+body+FOOT.format(w=1440,h=1240))
canvas={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-08T19:00:00Z"},"title":"Kilroy — branding, exploration 1","launch":{"view":"canvas"},"pages":[],
 "boards":{"Main.dc.html":{"x":0,"y":0,"w":1440,"h":1240,"title":"La famille Kilroy"},
   "Dir-A.dc.html":{"x":1520,"y":0,"w":1440,"h":820,"title":"A — Kilroy redessiné"},
   "Dir-B.dc.html":{"x":3040,"y":0,"w":1440,"h":820,"title":"B — Les yeux"},
   "Dir-C.dc.html":{"x":1520,"y":940,"w":1440,"h":820,"title":"C — Par-dessus la tuile"},
   "Dir-D.dc.html":{"x":3040,"y":940,"w":1440,"h":820,"title":"D — Le mot KILROY"}},
 "order":["Main.dc.html","Dir-A.dc.html","Dir-B.dc.html","Dir-C.dc.html","Dir-D.dc.html"],"notes":{},"designSystems":[]}
json.dump(canvas,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
print(len(body))
