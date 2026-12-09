src=open('dir_f.py').read()
exec(src.split("pixsizes=")[0])
K='kilroy-dessin.svg'
def stacked(c,col,a,W=300,h=360):
    return (f'<div style="background:{c};border-radius:12px;height:{h}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{W*.035:.0f}px">'
            f'{S(K,W,col,acc=a)}<div style="font-size:{W*.39:.0f}px;font-weight:700;letter-spacing:-.04em;color:{col};line-height:.8">Kilroy</div></div>')
prods=[('#5ea2ff','Kilroy FP'),('#f5a524','Kilroy guitar factory'),('#9f8cff','Kilroy ATS')]
mini=''.join(f'<div style="flex:1;min-width:0">{stacked(bg,ink,a,120,180)}</div>' for a,n in prods)
tiles=''.join(f'<div style="display:flex;align-items:center;gap:14px"><div style="width:72px;height:72px;border-radius:16px;background:{DARK["raise_"]};display:flex;align-items:center;justify-content:center;flex:none">{S(K,60,"#ffffff",acc=a)}</div><span style="font-size:20px;font-weight:650;letter-spacing:-.025em;color:{ink}">{n}</span></div>' for a,n in prods)
sizes=''.join(S(K,s,ink,acc='#f5a524') for s in (32,48,64,96))
fav=S('favicon-16.svg',16,ink,acc='#f5a524')+''.join(S('favicon-dessin-32.svg',s,ink,acc='#f5a524') for s in (32,48))
def tab(icon,n,dark=True):
    b,fg=(DARK['raise_'],ink) if dark else ('#ffffff',lnk)
    return f'<div style="display:flex;align-items:center;gap:8px;background:{b};border-radius:8px 8px 0 0;padding:8px 12px;width:190px;box-sizing:border-box">{icon}<span style="font-size:12px;color:{fg};white-space:nowrap">{n}</span></div>'
tabs=''.join(tab(S('favicon-16.svg',16,ink if d else lnk,acc=a),n,d) for (a,n),d in zip(prods,(True,False,True)))
body=f'''<div style="width:1440px;box-sizing:border-box;padding:48px;background:{bg};color:{ink};font-family:Geist, system-ui, sans-serif;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;align-items:baseline;gap:20px;flex-wrap:wrap">
<h1 style="margin:0;font-size:34px;font-weight:600;letter-spacing:-.02em">Ton dessin + Geist</h1>
<p style="margin:0;font-size:15px;color:{soft};max-width:940px">Le dessin de ton PNG, vectorisé : le trait prend la couleur du texte, les deux pixels celle du produit. Dessous, « Kilroy » en Geist 700, la police des apps.</p>
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr)) minmax(0,1.1fr);gap:24px">
{stacked(DARK['surf'],ink,'#00c48c')}
{stacked(lbg,lnk,'#00a676')}
{card(f"""{label('Une couleur par produit : seuls les pixels changent')}
<div style="display:flex;gap:10px;margin-top:-8px">{mini}</div>
<div style="display:flex;flex-direction:column;gap:12px">{tiles}</div>""")}
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">
{card(f"""{label('Tailles réelles : 32 · 48 · 64 · 96 px')}{row(bg,sizes)}""")}
{card(f"""{label('Favicon : 16 px, zoom sur le haut droit du 32 · 32 et 48 px, ton dessin au trait épaissi')}{row(bg,fav,'align-items:center')}
<div style="display:flex;gap:8px;flex-wrap:wrap">{tabs}</div>""")}
</div>
</div>
'''
open('project/Dir-K.dc.html','w').write(HEAD.format(title='Ton dessin + Geist')+body+FOOT.format(w=1440,h=940))
c=json.load(open('project/canvas.json'))
c['boards']['Dir-K.dc.html']={"x":0,"y":3140,"w":1440,"h":940,"title":"Ton dessin + Geist"}
if 'Dir-K.dc.html' not in c['order']: c['order'].append('Dir-K.dc.html')
json.dump(c,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
print(body.count('/>'),len(body))
