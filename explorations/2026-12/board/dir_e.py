exec(open('gen.py').read().split("files={}")[0])
def E(size,col,tile=None,small=False,pad=.06):
    attrs,body=inner('e-monoline-petit.svg' if small else 'e-monoline.svg'); v=32 if small else 64
    t=f'<rect width="{v}" height="{v}" rx="{v*.22}" fill="{tile}"></rect><g transform="translate({v*pad} {v*pad}) scale({1-2*pad})">' if tile else '<g>'
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 {v} {v}" style="color:{col};display:block">{t}<g {attrs}>{body}</g></g></svg>'
ink,bg,lbg,link=DARK['ink'],DARK['bg'],LIGHT['bg'],LIGHT['ink']
def stacked(c,col):
    return f'<div style="background:{c};border-radius:12px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="margin-top:-40px">{E(220,col)}</div><div style="margin-top:-60px;font-size:68px;font-weight:650;letter-spacing:-.04em;color:{col};line-height:1">Kilroy</div></div>'
def side(p):
    k,name,desc,a,ai,la,lai=p
    nm={'kfp':'Kilroy FP','kgf':'Kilroy guitar factory','ats':'Kilroy ATS'}[k]
    return f'<div style="display:flex;align-items:center;gap:16px">{E(64,ai,a,pad=.02)}<span style="font-size:20px;font-weight:650;letter-spacing:-.025em;color:{ink}">{nm}</span></div>'
def peek_half(top,col):
    clipv="0 0 calc(100% - 64px) 0" if top else "64px 0 0 0"
    return f'<div style="position:absolute;inset:0;clip-path:inset({clipv})">{E(112,col)}</div>'
badge=(f'<div style="position:relative;margin-top:56px;background:{ink};border-radius:20px;padding:16px 130px 16px 24px;font-size:44px;font-weight:650;letter-spacing:-.04em;color:{bg};line-height:1.1;align-self:flex-start">Kilroy'
       f'<div style="position:absolute;right:30px;top:-64px;width:112px;height:112px">{peek_half(True,ink)}{peek_half(False,bg)}</div></div>')
def strip(c,col,tile=None,small=True):
    return f'<div style="display:flex;align-items:flex-end;gap:16px;background:{c};border-radius:8px;padding:14px 16px">'+''.join(E(s,col,tile,small and s<48,pad=.04) for s in (16,24,32,48,64))+'</div>'
body=f'''<div style="width:1440px;box-sizing:border-box;padding:48px;background:{bg};color:{ink};font-family:Geist, system-ui, sans-serif;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;align-items:baseline;gap:20px;flex-wrap:wrap">
<h1 style="margin:0;font-size:34px;font-weight:600;letter-spacing:-.02em">E — Monoline, d’après ChatGPT</h1>
<p style="margin:0;font-size:15px;color:{DARK['soft']};max-width:860px">Ce que les propositions de ChatGPT font mieux, redessiné en vrai vectoriel : la tête au trait, les yeux en pilules, le long nez qui passe devant le mur, les jointures qui l’agrippent.</p>
</div>
<div style="display:grid;grid-template-columns:560px minmax(0,1fr) minmax(0,1fr);gap:24px">
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">{stacked(DARK['surf'],ink)}{stacked(lbg,link)}</div>
<div style="background:{DARK['surf']};border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:16px">
{label('Icône + nom, par produit')}
<div style="display:flex;flex-direction:column;gap:14px;margin-top:-8px">{''.join(side(p) for p in PROD)}</div>
{label('Le badge : Kilroy regarde par-dessus le bord')}
{badge}
</div>
<div style="background:{DARK['surf']};border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:10px">
{label('Taille réelle : 16 · 24 · 32 · 48 · 64 px (version simplifiée sous 48)')}
{strip(bg,ink)}
{strip(lbg,link)}
{strip(bg,PROD[1][4],PROD[1][3])}
<div style="font-size:13px;line-height:1.5;color:{DARK['soft']};margin-top:6px">À 16 px, une seule jointure par main et des traits plus épais ; ça reste la limite de ce dessin. Pour un favicon, C tient mieux.</div>
</div>
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;font-size:14px;line-height:1.5">
<div><span style="color:#4ade80;font-weight:600">✓ Repris</span><span style="color:{DARK['soft']}"> · le trait unique, plus chaleureux que nos formes pleines ; les mains en jointures, qui se lisent mieux que des traits ; le « Kilroy » en minuscules sous le dessin (01, 04) ; le badge où il dépasse du bord (06).</span></div>
<div><span style="color:#ff8a52;font-weight:600">! Laissé</span><span style="color:{DARK['soft']}"> · les images de ChatGPT sont des dessins approximatifs (mains de tailles différentes, mur interrompu, icône qui déborde de sa tuile) ; l’écriture cursive (05) et le K géant (03) ne tiennent pas en petit.</span></div>
</div>
</div>
'''
open('project/Dir-E.dc.html','w').write(HEAD.format(title='E — Monoline')+body+FOOT.format(w=1440,h=820))
import json
c=json.load(open('project/canvas.json'))
c['boards']['Dir-E.dc.html']={"x":0,"y":1360,"w":1440,"h":820,"title":"E — Monoline, d’après ChatGPT"}
if 'Dir-E.dc.html' not in c['order']: c['order'].append('Dir-E.dc.html')
json.dump(c,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
print(body.count('/>'), len(body))
