import sys
def rects(rows, ch='#'):
    out=[]
    for y,r in enumerate(rows):
        x=0
        while x<len(r):
            if r[x]==ch:
                x0=x
                while x<len(r) and r[x]==ch: x+=1
                out.append(f'<rect x="{x0}" y="{y}" width="{x-x0}" height="1"/>')
            else: x+=1
    return ''.join(out)
def svg(rows, comment, accent_rows=None):
    w=max(len(r) for r in rows); h=len(rows)
    acc = f'<g fill="var(--kilroy-accent, currentColor)">{rects(accent_rows,"+")}</g>' if accent_rows else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">\n  <!-- {comment} -->\n  <g fill="currentColor">{rects(rows)}</g>{acc}\n</svg>\n'
