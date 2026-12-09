exec(open('gen.py').read().split("files={}")[0])
import json
def S(n,w,col,tile=None,acc=None,pad=0,h=None):
    s=open(f'{L}/{n}').read(); vb=re.search(r'viewBox="([^"]*)"',s).group(1); vw,vh=map(float,vb.split()[2:])
    attrs,body=inner(n)
    h=h or round(w*vh/vw,2)
    t=f'<rect width="{vw}" height="{vh}" rx="{vw*.22}" fill="{tile}" shape-rendering="geometricPrecision"></rect>' if tile else ''
    g=f'<g transform="translate({vw*pad} {vh*pad}) scale({1-2*pad})">' if pad else '<g>'
    st=f'color:{col};display:block;flex:none;'+(f'--kilroy-accent:{acc};' if acc else '')
    return f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="{vb}" style="{st}" {attrs}>{t}{g}{body}</g></svg>'
ink,bg,lbg,lnk,surf,sec,soft=DARK['ink'],DARK['bg'],LIGHT['bg'],LIGHT['ink'],DARK['surf'],DARK['sec'],DARK['soft']
PX=[('#5ea2ff','#1a5fc7','Kilroy FP'),('#f5a524','#b86e00','Kilroy guitar factory'),('#9f8cff','#5b45d6','Kilroy ATS')]
def card(inner,ex=''): return f'<div style="background:{surf};border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:14px;{ex}">{inner}</div>'
def row(c,inner,ex=''): return f'<div style="background:{c};border-radius:8px;padding:14px 16px;display:flex;align-items:flex-end;gap:16px;{ex}">{inner}</div>'
pixsizes=''.join(S('f-pixel-16.svg',s,ink) for s in (16,32,48))+''.join(S('f-pixel-24.svg',s,ink) for s in (24,48))
pixsizesl=''.join(S('f-pixel-16.svg',s,lnk) for s in (16,32,48))+''.join(S('f-pixel-24.svg',s,lnk) for s in (24,48))
tiles=''.join(S('f-pixel-24.svg',72,acci,tile=a) for a,acci in [(ink,bg),('#f5a524','#1a1206'),('#9f8cff','#140d33')])
eightbit=f'<div style="display:flex;flex-direction:column;align-items:center">{S("f-pixel-24.svg",168,ink)}<div style="margin-top:-36px">{S("f-pixel-mot.svg",224,ink)}</div></div>'
glock=''.join(f'<div style="display:flex;align-items:center;gap:14px">{S("g-minimal-pixel.svg",56,ink,acc=a)}<span style="font-size:20px;font-weight:650;letter-spacing:-.025em;color:{ink}">{n}</span></div>' for a,la,n in PX)
glockl=''.join(f'<div style="display:flex;align-items:center;gap:8px">{S("g-minimal-pixel.svg",32,lnk,acc=la)}<span style="font-size:13px;font-weight:650;letter-spacing:-.02em;color:{lnk};white-space:nowrap">{n.replace("Kilroy ","")}</span></div>' for a,la,n in PX)
gsizes=''.join(S('g-minimal-pixel.svg',s,ink,acc='#f5a524') for s in (16,24,32,48))+''.join(S('g-minimal-pixel.svg',s,'#ffffff',tile='#23272c',acc='#f5a524',pad=.08) for s in (32,56))
def wm(a,size=44):
    return (f'<span style="position:relative;display:inline-block;font-size:{size}px;font-weight:650;letter-spacing:-.04em;color:{ink};line-height:1.1;padding-right:{size*.42:.0f}px">Kilroy'
            f'<svg aria-hidden="true" width="{size*.34:.0f}" height="{size*.34:.0f}" viewBox="0 0 2 2" style="position:absolute;right:0;top:{size*.08:.0f}px" shape-rendering="crispEdges"><rect x="1" y="0" width="1" height="1" fill="{a}"></rect><rect x="0" y="1" width="1" height="1" fill="{a}"></rect></svg></span>')
body=f'''<div style="width:1440px;box-sizing:border-box;padding:48px;background:{bg};color:{ink};font-family:Geist, system-ui, sans-serif;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;align-items:baseline;gap:20px;flex-wrap:wrap">
<h1 style="margin:0;font-size:34px;font-weight:600;letter-spacing:-.02em">F — Les pixels</h1>
<p style="margin:0;font-size:15px;color:{soft};max-width:900px">D’après la 3e planche de ChatGPT. Deux idées : un Kilroy dessiné pixel par pixel, net à 16 px ; et un Kilroy minimal d’une seule couleur, où seuls quelques pixels prennent la couleur du produit.</p>
</div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px">
{card(f"""{label('Pixel : sur la grille, 16×16 et 24×24 (taille réelle, puis ×2 et ×3)')}
<div style="display:flex;flex-direction:column;gap:10px;margin-top:-8px">{row(bg,pixsizes)}{row(lbg,pixsizesl)}</div>
<div style="display:flex;gap:16px">{tiles}</div>
<div style="background:{bg};border-radius:8px;padding:16px;display:flex;justify-content:center">{eightbit}</div>""")}
{card(f"""{label('Minimal + traînée de pixels : la couleur du produit, rien d’autre')}
<div style="display:flex;flex-direction:column;gap:14px;margin-top:-8px">{glock}</div>
{row(lbg,glockl,'align-items:center;gap:18px;flex-wrap:wrap')}
{row(bg,gsizes)}""")}
{card(f"""{label('Le mot + l’accent : deux pixels après le y')}
<div style="display:flex;flex-direction:column;gap:12px;margin-top:-8px">{''.join(f'<div style="background:{bg};border-radius:8px;padding:12px 16px">{wm(a)}</div>' for a,la,n in PX)}</div>
<div style="font-size:13px;line-height:1.5;color:{soft}">Le même accent partout : sur un site, une facture, un PDF, un écran de démarrage. Le mot reste en Geist, la police des apps.</div>""")}
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;font-size:14px;line-height:1.5">
<div><span style="color:#4ade80;font-weight:600">✓ Forces</span><span style="color:{soft}"> · le pixel règle le 16 px, enfin net ; la traînée de pixels porte la couleur du produit sans toucher au Kilroy : elle répond à « ambre partout ou une couleur par produit » ; ça va bien avec des apps d’atelier et de chiffres.</span></div>
<div><span style="color:#ff8a52;font-weight:600">! Limites</span><span style="color:{soft}"> · le 8-bit complet fait rétro, plus jeu vidéo que finance ; la traînée seule, sans le Kilroy, ne dit rien ; le bleu de KFP est aussi sa couleur de lien : à trancher.</span></div>
</div>
</div>
'''
open('project/Dir-F.dc.html','w').write(HEAD.format(title='F — Les pixels')+body+FOOT.format(w=1440,h=880))
c=json.load(open('project/canvas.json'))
c['boards']['Dir-F.dc.html']={"x":1520,"y":1880,"w":1440,"h":880,"title":"F — Les pixels"}
if 'Dir-F.dc.html' not in c['order']: c['order'].append('Dir-F.dc.html')
json.dump(c,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
print(body.count('/>'),len(body))
