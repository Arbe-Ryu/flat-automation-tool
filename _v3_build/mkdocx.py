import pypandoc, docx, subprocess
from docx.shared import Pt, Mm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
# reference doc
subprocess.run(['python3','-c','import pypandoc;open("ref.docx","wb").write(b"")'])
ref=pypandoc.convert_text('x','docx',format='md',outputfile='ref_base.docx')
d=docx.Document('ref_base.docx')
FONT='NanumGothic'
for s in d.styles:
    try:
        f=s.font; f.name=FONT
        rpr=s.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
        if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii','w:hAnsi','w:eastAsia','w:cs'): rf.set(qn(a),FONT)
    except Exception: pass
for name,sz in [('Normal',10),('Body Text',10),('First Paragraph',10),('Compact',9),('Heading 1',16),('Heading 2',13),('Heading 3',11.5),('Heading 4',10.5),('Source Code',8),('Title',20)]:
    try: d.styles[name].font.size=Pt(sz)
    except KeyError: pass
for h in ['Heading 1','Heading 2','Heading 3','Heading 4','Title']:
    try: d.styles[h].font.color.rgb=RGBColor(0x1F,0x3A,0x5F)
    except KeyError: pass
sec=d.sections[0]; sec.page_width=Mm(210); sec.page_height=Mm(297)
for m in ('left_margin','right_margin'): setattr(sec,m,Mm(18))
sec.top_margin=Mm(18); sec.bottom_margin=Mm(18)
d.save('ref.docx')
pypandoc.convert_file('../PRD_도식화자동화툴_v3_가최종.md','docx',outputfile='../PRD_도식화자동화툴_v3_가최종.docx',
  extra_args=['--toc','--toc-depth=2','--reference-doc=ref.docx','--resource-path=/workspace/flat-tool',
              '--metadata=title:PRD 도식화·작업지시서 자동화 툴 v3 (가최종)','--metadata=toc-title:목차'],
  format='markdown+pipe_tables-yaml_metadata_block-tex_math_dollars-multiline_tables-simple_tables-grid_tables-subscript-superscript')
# post: table borders, header shading, font size
D=docx.Document('../PRD_도식화자동화툴_v3_가최종.docx')
def border(tbl):
    tblPr=tbl._tbl.tblPr
    b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'999999'); b.append(x)
    old=tblPr.find(qn('w:tblBorders'))
    if old is not None: tblPr.remove(old)
    tblPr.append(b)
    w=tblPr.find(qn('w:tblW'))
    if w is None: w=OxmlElement('w:tblW'); tblPr.append(w)
    w.set(qn('w:type'),'pct'); w.set(qn('w:w'),'5000')
for t in D.tables:
    border(t)
    for ri,row in enumerate(t.rows):
        for c in row.cells:
            if ri==0:
                tcPr=c._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),'DCE6F1'); tcPr.append(sh)
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.size=Pt(8.5)
                    if ri==0: r.font.bold=True
# images width
for s in D.inline_shapes:
    if s.width>Mm(174): r=Mm(174)/s.width; s.width=int(s.width*r); s.height=int(s.height*r)
D.save('../PRD_도식화자동화툴_v3_가최종.docx'); print('tables',len(D.tables),'imgs',len(D.inline_shapes))
