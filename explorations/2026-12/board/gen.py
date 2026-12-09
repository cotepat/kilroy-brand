import json, re, itertools
import os; L=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logos')  # the archived explorations; the final mark is in /logos
cnt=itertools.count()
DARK=dict(bg='#0c0d0f',surf='#131518',muted='#1a1d21',raise_='#23272c',ink='#e8e9eb',soft='#b4b9c0',sec='#8e939b',line='rgba(255,255,255,.07)',strong='rgba(255,255,255,.13)')
LIGHT=dict(bg='#f4f4f2',surf='#ffffff',ink='#17181a',sec='#5c6068')
PROD=[('kfp','Kilroy FP','planification financière','#e8e9eb','#0c0d0f','#17181a','#ffffff'),
      ('kgf',"Kilroy's guitar factory",'lutherie','#f5a524','#1a1206','#b86e00','#ffffff'),
      ('ats','ATS','Adaptive Trend Shield','#9f8cff','#140d33','#5b45d6','#ffffff')]
def inner(name):
    s=open(f'{L}/{name}').read()
    attrs=s.split('<svg',1)[1].split('>',1)[0]
    attrs=re.sub(r'xmlns="[^"]*"|viewBox="[^"]*"','',attrs).strip()
    body=s.split('>',1)[1].rsplit('</svg>',1)[0]
    body=re.sub(r'<!--.*?-->','',body,flags=re.S)
    body=re.sub(r'<(path|circle|rect|ellipse|polyline|stop)([^>]*?)\s*/>',r'<\1\2></\1>',body)
    return attrs, re.sub(r'\s*\n\s*','',body)
def mark(d,size,ink,tile=None):
    """d in a,b,c. ink = glyph colour; tile = tile colour (None = bare)."""
    if d=='c':
        attrs,body=inner('c-par-dessus.svg'); i=next(cnt)
        body=body.replace('id="m"',f'id="m{i}"').replace('url(#m)',f'url(#m{i})')
        col=tile or ink
        return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 32 32" style="color:{col};display:block">{body}</svg>'
    attrs,body=inner({'a':'a-kilroy-epure.svg','b':'b-les-yeux.svg'}[d])
    t=f'<rect width="32" height="32" rx="7" fill="{tile}"></rect><g transform="translate(3 3) scale(.8125)">' if tile else '<g>'
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 32 32" style="color:{ink};display:block">{t}<g {attrs}>{body}</g></g></svg>'
def wordmark(size,col,i=None):
    i=next(cnt)
    o=(f'<svg aria-hidden="true" viewBox="0 0 32 20" style="width:.74em;height:.4625em;overflow:visible;margin:0 .04em 0 .03em;vertical-align:0">'
       f'<defs><mask id="w{i}"><rect x="-10" y="-10" width="60" height="50" fill="#fff"></rect><circle cx="11.2" cy="11.5" r="2.6" fill="#000"></circle><circle cx="20.8" cy="11.5" r="2.6" fill="#000"></circle></mask></defs>'
       f'<path d="M0.5 20 A15.5 15.5 0 0 1 31.5 20 Z" fill="currentColor" mask="url(#w{i})"></path></svg>')
    return (f'<span role="img" aria-label="Kilroy" style="position:relative;display:inline-block;font-size:{size}px;color:{col};font-weight:700;letter-spacing:.02em;line-height:1;white-space:nowrap;padding-bottom:.12em">KILR{o}Y'
            f'<span style="position:absolute;left:-.06em;right:-.06em;bottom:0;height:.08em;background:currentColor;border-radius:.04em"></span></span>')
def dmark(size,ink,tile=None):
    # D's icon: the peeking O on the wall, alone
    i=next(cnt)
    g=(f'<defs><mask id="d{i}"><rect x="-10" y="-10" width="60" height="60" fill="#fff"></rect><circle cx="12" cy="16.6" r="2.3" fill="#000"></circle><circle cx="20" cy="16.6" r="2.3" fill="#000"></circle></mask></defs>'
       f'<path d="M4 22 A12 12 0 0 1 28 22 Z" fill="currentColor" mask="url(#d{i})"></path><rect x="2.5" y="22.8" width="27" height="3" rx="1.5" fill="currentColor"></rect>')
    t=f'<rect width="32" height="32" rx="7" fill="{tile}"></rect><g transform="translate(3 2) scale(.8125)">' if tile else '<g>'
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 32 32" style="color:{ink};display:block">{t}{g}</g></svg>'
def M(d,size,ink,tile=None): return dmark(size,ink,tile) if d=='d' else mark(d,size,ink,tile)

HEAD='''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400..700&family=Geist+Mono:wght@400..600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#f5a524}}a:hover{{color:#ffc35c}}
</style>
</helmet>
'''
FOOT='''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def label(t,col=DARK['sec']): return f'<div style="font-size:12px;color:{col};margin-bottom:10px">{t}</div>'
def tab(d,p):
    k,name,_,acc,acci,lacc,lacci=p
    ic = M(d,16,acci,acc) if d!='c' else M('c',16,None,acc)
    return (f'<div style="display:flex;align-items:center;gap:8px;background:{DARK["raise_"]};border-radius:8px 8px 0 0;padding:8px 12px;width:200px;box-sizing:border-box">'
            f'{ic}<span style="font-size:12px;color:{DARK["ink"]};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{name}</span></div>')
def lockup(d,p,dark=True):
    k,name,desc,acc,acci,lacc,lacci=p
    ink=DARK['ink'] if dark else LIGHT['ink']; sec=DARK['sec'] if dark else LIGHT['sec']
    if d=='d':
        prod={'kfp':'FP','kgf':'guitar factory','ats':'ATS'}[k]
        return (f'<div style="display:flex;align-items:baseline;gap:10px">{wordmark(22,ink)}'
                f'<span style="font-size:20px;font-weight:500;color:{acc if k!="kfp" else sec};letter-spacing:-.01em">{prod}</span></div>')
    ic = M(d,32,acci,acc) if d!='c' else M('c',32,None,acc)
    return (f'<div style="display:flex;align-items:center;gap:12px">{ic}<div><div style="font-size:18px;font-weight:600;color:{ink};letter-spacing:-.02em;line-height:1.2">{name}</div>'
            f'<div style="font-size:12px;color:{sec}">{desc}</div></div></div>')

def direction(d,title,sub,pros,cons):
    big_dark = wordmark(56,DARK["ink"]) if d=='d' else M(d,170,DARK['ink'])
    big_light= wordmark(56,LIGHT["ink"]) if d=='d' else M(d,170,LIGHT['ink'])
    sizes=(16,24,32,48,64)
    def strip(bg,ink,tile=None,tink=None):
        return (f'<div style="display:flex;align-items:flex-end;gap:16px;background:{bg};border-radius:8px;padding:14px 16px">'
                + ''.join(M(d,s,tink or ink,tile) if not (d=='c' and tile) else M('c',s,None,tile) for s in sizes)+'</div>')
    icons=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{M(d,88,p[4],p[3]) if d!="c" else M("c",88,None,p[3])}<span style="font-size:12px;color:{DARK["sec"]}">{p[0].upper()}</span></div>' for p in PROD)
    lightlock=lockup(d,PROD[1],dark=False)
    body=f'''<div style="width:1440px;box-sizing:border-box;padding:48px;background:{DARK['bg']};color:{DARK['ink']};font-family:Geist, system-ui, sans-serif;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;align-items:baseline;gap:20px;flex-wrap:wrap">
<h1 style="margin:0;font-size:34px;font-weight:600;letter-spacing:-.02em">{title}</h1>
<p style="margin:0;font-size:15px;color:{DARK['soft']};max-width:820px">{sub}</p>
</div>
<div style="display:grid;grid-template-columns:560px minmax(0,1fr) minmax(0,1fr);gap:24px">
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">
<div style="background:{DARK['surf']};border-radius:12px;height:300px;display:flex;align-items:center;justify-content:center">{big_dark}</div>
<div style="background:{LIGHT['bg']};border-radius:12px;height:300px;display:flex;align-items:center;justify-content:center">{big_light}</div>
</div>
<div style="background:{DARK['surf']};border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:10px">
{label('Taille réelle : 16 · 24 · 32 · 48 · 64 px')}
{strip(DARK['bg'],DARK['ink'])}
{strip(LIGHT['bg'],LIGHT['ink'])}
{strip(DARK['bg'],DARK['ink'],PROD[1][3],PROD[1][4])}
<div style="font-size:12px;color:{DARK['sec']};margin-top:6px">Dans un onglet de navigateur</div>
<div style="display:flex;flex-direction:column;gap:6px">{''.join(tab(d,p) for p in PROD)}</div>
</div>
<div style="background:{DARK['surf']};border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:18px">
{label('Icônes d’app, une couleur par produit')}
<div style="display:flex;gap:20px;margin-top:-8px">{icons}</div>
<div style="display:flex;flex-direction:column;gap:14px">{''.join(lockup(d,p) for p in PROD)}</div>
<div style="background:{LIGHT['bg']};border-radius:8px;padding:12px 14px">{lightlock}</div>
</div>
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;font-size:14px;line-height:1.5">
<div><span style="color:#4ade80;font-weight:600">✓ Forces</span><span style="color:{DARK['soft']}"> · {pros}</span></div>
<div><span style="color:#ff8a52;font-weight:600">! Limites</span><span style="color:{DARK['soft']}"> · {cons}</span></div>
</div>
</div>
'''
    return body

DIRS=[('a','A — Kilroy redessiné','Le dessin classique (trois cheveux, le nez, les doigts sur le mur), refait d’un trait plus épais que le logo actuel de KFP.',
       'reconnu au premier coup d’œil par qui connaît « Kilroy was here » ; garde l’histoire du logo actuel.',
       'le plus chargé des quatre : à 16 px les doigts et les cheveux se confondent ; on aurait besoin d’une version simplifiée pour le favicon.'),
      ('b','B — Les yeux','Kilroy sans sa tête : deux grands yeux qui guettent par-dessus le mur, et le nez qui pend.',
       'le plus expressif ; se lit encore à 16 px ; facile à animer (les pupilles bougent).',
       'plus « cartoon » que les deux apps, qui sont sobres ; on y voit un hibou ou des lunettes avant d’y voir Kilroy.'),
      ('c','C — Par-dessus la tuile','La tuile de l’app est le mur : la tête de Kilroy dépasse en haut, le nez pend sur la tuile.',
       'silhouette unique, pas un carré de plus ; la couleur du produit remplit tout ; tient très bien à 16 px.',
       'moins de place pour du détail à l’intérieur ; la forme n’est pas carrée, à vérifier dans les icônes iOS.'),
      ('d','D — Le mot KILROY','Un mot-symbole : le O de KILROY est la tête qui regarde par-dessus le mur. L’icône seule garde le O et le mur.',
       'nomme la marque, utile sur un site, une facture ou un PDF ; s’accorde à Geist, la police des deux apps.',
       'en icône seule, il ne reste que le O sur le mur ; se combine bien avec C comme icône.')]
files={}
for d,t,s,p,c in DIRS:
    fn=f'Dir-{d.upper()}.dc.html'
    files[fn]=HEAD.format(title=t)+direction(d,t,s,p,c)+FOOT.format(w=1440,h=820)
for fn,c in files.items(): open(f'project/{fn}','w').write(c)
print({k:len(v) for k,v in files.items()})
