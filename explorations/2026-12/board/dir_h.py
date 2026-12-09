src=open('dir_f.py').read()
exec(src.split("pixsizes=")[0])
def stacked(c,col,a):
    return f'<div style="background:{c};border-radius:12px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center">{S("h-hybride.svg",200,col,acc=a)}<div style="margin-top:-36px;font-size:60px;font-weight:650;letter-spacing:-.04em;color:{col};line-height:1">Kilroy</div></div>'
tiles=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{S("h-hybride.svg",88,"#ffffff",tile=DARK["raise_"],acc=a)}<span style="font-size:12px;color:{sec}">{n.replace("Kilroy ","")}</span></div>' for a,la,n in PX)
side=''.join(f'<div style="display:flex;align-items:center;gap:12px">{S("h-hybride.svg",48,ink,acc=a)}<span style="font-size:20px;font-weight:650;letter-spacing:-.025em;color:{ink}">{n}</span></div>' for a,la,n in PX)
sizes=''.join(S('h-hybride.svg',s,ink,acc='#f5a524') for s in (24,32,48,64))
fav=''.join(S('f-pixel-16.svg',s,ink) for s in (16,32))
tabs=''.join(f'<div style="display:flex;align-items:center;gap:8px;background:{DARK["raise_"]};border-radius:8px 8px 0 0;padding:8px 12px;width:200px;box-sizing:border-box">{S("f-pixel-16.svg",16,ink)}<span style="font-size:12px;color:{ink}">{n}</span></div>' for a,la,n in PX)
body=f'''<div style="width:1440px;box-sizing:border-box;padding:48px;background:{bg};color:{ink};font-family:Geist, system-ui, sans-serif;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;align-items:baseline;gap:20px;flex-wrap:wrap">
<h1 style="margin:0;font-size:34px;font-weight:600;letter-spacing:-.02em">H — L’hybride</h1>
<p style="margin:0;font-size:15px;color:{soft};max-width:920px">D’après la 4e planche de ChatGPT : la tête au trait dont l’épaule se défait en pixels, deux pixels qui s’envolent dans la couleur du produit, les doigts sur le mur. Tout ce qu’on a vu, en un seul dessin.</p>
</div>
<div style="display:grid;grid-template-columns:560px minmax(0,1fr) minmax(0,1fr);gap:24px">
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">{stacked(DARK['surf'],ink,'#f5a524')}{stacked(lbg,lnk,'#5b45d6')}</div>
{card(f"""{label('Icônes d’app : le même Kilroy, seuls les pixels changent')}
<div style="display:flex;gap:18px;margin-top:-8px">{tiles}</div>
<div style="display:flex;flex-direction:column;gap:12px">{side}</div>""")}
{card(f"""{label('À 24 px et plus : l’hybride')}
{row(bg,sizes)}
{label('Sous 24 px : le Kilroy en pixels, net à 16')}
{row(bg,fav,'align-items:center')}
<div style="display:flex;flex-direction:column;gap:6px">{tabs}</div>""")}
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;font-size:14px;line-height:1.5">
<div><span style="color:#4ade80;font-weight:600">✓ Forces</span><span style="color:{soft}"> · du caractère (les doigts, le nez) et une signature digitale (l’épaule en pixels) ; la couleur du produit ne touche que deux pixels : une famille, trois produits ; il a un petit frère en pixels pour le favicon.</span></div>
<div><span style="color:#ff8a52;font-weight:600">! Limites</span><span style="color:{soft}"> · trop détaillé sous 24 px, d’où le favicon en pixels ; deux dessins à tenir cohérents ; le bleu de KFP reste à trancher.</span></div>
</div>
</div>
'''
open('project/Dir-H.dc.html','w').write(HEAD.format(title='H — L’hybride')+body+FOOT.format(w=1440,h=720))
c=json.load(open('project/canvas.json'))
c['boards']['Dir-H.dc.html']={"x":0,"y":2300,"w":1440,"h":720,"title":"H — L’hybride"}
if 'Dir-H.dc.html' not in c['order']: c['order'].append('Dir-H.dc.html')
json.dump(c,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
print(body.count('/>'),len(body))
