"""Render THIMUN-style English practice resolutions and separate study overlays."""
from pathlib import Path
import argparse, json, os, re
from io import BytesIO
from html import escape
import pymupdf as pdf
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def fonts():
    roots = [Path(os.getenv("MUN_FONT_DIR", ".")), Path("/System/Library/Fonts/Supplemental"),
             Path("C:/Windows/Fonts"), Path("/usr/share/fonts/truetype/msttcorefonts")]
    for name, suffix, code in [('TNR','',''),('TNRB',' Bold','bd'),('TNRI',' Italic','i')]:
        filenames = ['Times New Roman'+suffix+'.ttf', 'times'+code+'.ttf',
                     ('Times New Roman'+suffix).replace(' ','_')+'.ttf']
        file = next((d/f for d in roots for f in filenames if (d/f).is_file()), None)
        if not file:
            raise SystemExit("Set MUN_FONT_DIR to a directory with Times New Roman regular, bold and italic TTF files.")
        pdfmetrics.registerFont(TTFont(name, str(file)))


def page(c, data, size):
    w,h = size
    left, right, y = 60, w-129, 58
    positions = []
    def line(markup, indent=0):
        nonlocal y
        p = Paragraph(markup, ParagraphStyle("body",fontName="TNR",fontSize=12,leading=14.6))
        height = p.wrap(right-left-indent,h)[1]
        if y+height > h-50:
            raise ValueError("Split this page between clauses and update guide indices.")
        p.drawOn(c,left+indent,h-y-height)
        y += height
    for name,value in data.get('fields',[]):
        line('<font name="TNRB">'+escape(name)+':</font> '+escape(value))
        y += 3
    if data.get("body"):
        y += 18
        line(escape(data['body']))
        y += 17
    for key,verb,words in data['clauses']:
        start=y
        if key=='pre':
            line('<font name="TNRI">'+escape(verb)+'</font> '+escape(words))
        elif key=='text':
            line(escape(words))
        else:
            indent=20 if re.fullmatch(r'\d+\.',key) else (60 if len(key)>2 else 40)
            c.setFont('TNR',12)
            c.drawString(left+indent-19,h-y-11.8,key)
            line(('<u>'+escape(verb)+'</u> ' if verb else '')+escape(words),indent)
        positions.append((start,y))
        y += 14
    c.showPage()
    return positions


GROUPS = {
    'Delivery': ('say','emphasize','pause'),
    'Strategy': ('think','defend','negotiate','fallback'),
    'Debate': ('ask','challenge'),
    'Study': ('remember','evidence'),
}
INK = tuple(c/255 for c in (139,38,53))


def annotate(p, notes, positions, layers):
    w,h=p.rect.width,p.rect.height
    x=w-103
    bottom=38
    for item in sorted(notes,key=lambda a:a[0]):
        idx,kind,words,*target=item
        if not 0 <= idx < len(positions):
            raise ValueError("Unknown clause index")
        group=next((g for g,keys in GROUPS.items() if kind in keys), None)
        if not group:
            raise ValueError(f"Unknown guide type {kind}")
        oc=layers[group]
        pen=dict(color=INK,width=.75,oc=oc)
        start,end=positions[idx]
        anchor=start+7
        if target:
            hits=p.search_for(target[0],clip=pdf.Rect(58,start-3,w-122,end+3))
            if not hits:
                raise ValueError('Check emphasis phrase: '+target[0])
            anchor=hits[0].y0+7
            for r in hits:
                if kind=='remember':
                    p.draw_rect(r+(-1.6,-.5,1.6,.5),radius=.48,**pen)
                if kind in ('say','emphasize'):
                    for offset in ([0,1.65] if kind=='emphasize' else [0]):
                        p.draw_line((r.x0,r.y1+offset),(r.x1,r.y1+offset),**pen)
            if kind=='pause':
                r=hits[-1]
                p.draw_line((r.x1+0.4,r.y1-2),(r.x1+3,r.y0+3),**pen)
        elif kind in ('say','emphasize','remember','pause'):
            raise ValueError(f"{kind} needs an exact phrase")
        if kind in ('defend','negotiate'):
            p.draw_polyline([(54,start+1),(49,start+1),(49,end-2),(54,end-2)],
                            dashes='[3 2] 0' if kind=='negotiate' else None,**pen)
        if not words:
            continue
        top=max(bottom,anchor-8)
        if top-anchor>36:
            raise ValueError("Spread notes across clauses or shorten them.")
        head=(w-124,anchor)
        if kind in ('evidence','ask'):
            symbol='?' if kind=='ask' else '[1]'
            if kind=='evidence':
                match=re.match(r'(\[\d+\])\s*(.+)', words)
                if not match:
                    raise ValueError("Evidence needs [number] and a locator")
                symbol,words=match.groups()
            p.insert_text((w-120,anchor+1),symbol,fontname='hebo',
                          fontsize=12 if kind=='ask' else 7,color=INK,oc=oc)
        elif kind=='challenge':
            p.draw_bezier((x-4,top+7),(x-9,top-3),(w-118,anchor-4),head,**pen)
        else:
            p.draw_line((x-4,top+6),head,**pen)
            if kind=='fallback':
                p.draw_polyline([(x-12,top+5),(x-10,top+12),(x-4,top+12)],**pen)
        if kind not in ('evidence','ask'):
            p.draw_polyline([(w-119,anchor-2.5),head,(w-119,anchor+2.5)],**pen)
        labels={'defend':'Keep','negotiate':'Negotiable','fallback':'Fallback',
                'challenge':'If challenged','think':'Consider','say':'Say'}
        for text,font,pt in [(labels.get(kind),'hebo',9),(words,'heit',9.5)]:
            if not text:
                continue
            text=text.translate(str.maketrans({"“":'"',"”":'"',"’":"'","‘":"'","–":"-","—":"-"}))
            text.encode("latin1")
            if top>h-45:
                raise ValueError("Shorten the guides.")
            room=p.insert_textbox(pdf.Rect(x,top,w-19,h-35),text,fontname=font,fontsize=pt,
                                  color=INK,oc=oc)
            if room<0:
                raise ValueError("Shorten the guides.")
            top=h-35-room+2
        bottom=top+10


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('output',type=Path,help="Clean PDF path")
    parser.add_argument('--guided',type=Path,help="Separate annotated PDF path")
    parser.add_argument('--letter',action='store_true')
    a=parser.parse_args()
    if a.guided and a.guided.resolve()==a.output.resolve():
        parser.error("Use distinct clean and guided filenames")
    data=json.loads(a.input.read_text(encoding='utf8'))
    if not data:
        parser.error('Provide at least one page')
    fonts()
    size=letter if a.letter else A4
    buf=BytesIO()
    c=Canvas(buf,pagesize=size)
    c.setTitle('Draft resolution' if data[0].get('fields') else 'Delegate speech')
    coords=[page(c,d,size) for d in data]
    c.save()
    if a.guided:
        doc=pdf.open(stream=buf.getvalue(),filetype='pdf')
        layers={name:doc.add_ocg(name,on=True) for name in GROUPS}
        for p,d,pos in zip(doc,data,coords):
            annotate(p,d.get('guides',[]),pos,layers)
        doc.save(a.guided,deflate=True)
    a.output.write_bytes(buf.getvalue())
