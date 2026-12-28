from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
FONT='Malgun Gothic'
NAVY=RGBColor(0x1d,0x2b,0x4a); GREY=RGBColor(0x66,0x66,0x66)
SC={'확정':'D9EAD3','공장제안':'FCE5CD','보류':'F4CCCC','해당없음':'EEEEEE','필수':'E8EEF7','[확인 필요]':'FFF2CC','초록':'D9EAD3','주황':'FCE5CD','빨강':'F4CCCC','MVP':'D9EAD3','2차':'FFF2CC','3차':'EEEEEE'}
doc=Document()
def setfont(style):
    style.font.name=FONT
    rpr=style.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:eastAsia','w:ascii','w:hAnsi','w:cs'): rf.set(qn(a),FONT)
st=doc.styles['Normal']; setfont(st); st.font.size=Pt(9.5)
st.paragraph_format.space_after=Pt(3); st.paragraph_format.line_spacing=1.2
for s in ['Heading 1','Heading 2','Heading 3','Title','List Bullet','List Number','Caption']:
    x=doc.styles[s]; setfont(x)
    if s.startswith('Heading') or s=='Title': x.font.color.rgb=NAVY; x.font.bold=True
doc.styles['Heading 1'].font.size=Pt(15); doc.styles['Heading 2'].font.size=Pt(11.5); doc.styles['Heading 3'].font.size=Pt(10)
for s,b,a in [('Heading 1',14,5),('Heading 2',9,3),('Heading 3',6,2)]:
    doc.styles[s].paragraph_format.space_before=Pt(b); doc.styles[s].paragraph_format.space_after=Pt(a)
sec=doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7)
sec.left_margin=sec.right_margin=Cm(1.8); sec.top_margin=Cm(1.7); sec.bottom_margin=Cm(1.6)
TEXTW=21-3.6
def field(par,code):
    for typ,txt in (('begin',None),(None,code),('end',None)):
        r=par.add_run(); r.font.size=Pt(7.5)
        if typ: e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),typ)
        else: e=OxmlElement('w:instrText'); e.set(qn('xml:space'),'preserve'); e.text=txt
        r._r.append(e)
def header_footer(htext,ftext):
    h=sec.header.paragraphs[0]; h.text=htext; h.runs[0].font.size=Pt(7.5); h.runs[0].font.color.rgb=GREY
    f=sec.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=f.add_run(ftext+'   |   '); r.font.size=Pt(7.5); r.font.color.rgb=GREY
    field(f,'PAGE'); r=f.add_run(' / '); r.font.size=Pt(7.5); field(f,'NUMPAGES')
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),hexc); tcPr.append(s)
def runs(p,t,size=None,color=None,bold=False):
    parts=str(t).split('**')
    for k,seg in enumerate(parts):
        if not seg: continue
        r=p.add_run(seg); r.bold=bold or (k%2==1)
        if size: r.font.size=Pt(size)
        if color: r.font.color.rgb=color
def H1(t,brk=False):
    p=doc.add_heading(t,1)
    if brk: p.paragraph_format.page_break_before=True
def H2(t): doc.add_heading(t,2)
def H3(t): doc.add_heading(t,3)
def P(t,size=None,color=None,bold=False,align=None,after=None):
    p=doc.add_paragraph(); runs(p,t,size,color,bold)
    if align: p.alignment=align
    if after is not None: p.paragraph_format.space_after=Pt(after)
    return p
def B(items,style='List Bullet'):
    for t in items:
        p=doc.add_paragraph(style=style); p.paragraph_format.space_after=Pt(1.5); runs(p,t)
def T(rows,widths,fs=8,statcols=(),header=True,shade_first=False):
    tot=sum(widths); widths=[w*TEXTW/tot for w in widths] if tot>TEXTW+0.01 else widths
    t=doc.add_table(rows=len(rows),cols=len(rows[0])); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,row in enumerate(rows):
        for j,val in enumerate(row):
            c=t.cell(i,j); c.text=''; lines=str(val).split('\n')
            for li,ln in enumerate(lines):
                p=c.paragraphs[0] if li==0 else c.add_paragraph()
                p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.08
                runs(p,ln,fs,RGBColor(255,255,255) if (header and i==0) else None,bold=(header and i==0) or (shade_first and j==0))
            if header and i==0: shade(c,'1D2B4A')
            elif shade_first and j==0: shade(c,'F2EEE4')
            elif j in statcols:
                for k,v in SC.items():
                    if str(val).startswith(k): shade(c,v); break
            c.width=Cm(widths[j])
    t.autofit=False
    for j,gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): gc.set(qn('w:w'),str(int(widths[j]*567)))
    tblPr=t._tbl.tblPr
    for e in tblPr.findall(qn('w:tblW')): tblPr.remove(e)
    tw=OxmlElement('w:tblW'); tw.set(qn('w:w'),str(int(sum(widths)*567))); tw.set(qn('w:type'),'dxa'); tblPr.append(tw)
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    if header:
        trPr=t.rows[0]._tr.get_or_add_trPr(); th=OxmlElement('w:tblHeader'); th.set(qn('w:val'),'true'); trPr.append(th)
    for r in t.rows:
        trPr=r._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); cs.set(qn('w:val'),'true'); trPr.append(cs)
    sp=doc.add_paragraph(); sp.paragraph_format.space_after=Pt(2); sp.paragraph_format.line_spacing=0.8
    return t
def BOX(title,text,fill='F2EEE4'):
    t=doc.add_table(rows=1,cols=1); t.style='Table Grid'; c=t.cell(0,0); shade(c,fill); c.text=''
    p=c.paragraphs[0]; runs(p,title,9,NAVY,True); p.paragraph_format.space_after=Pt(1)
    for ln in text if isinstance(text,list) else [text]:
        q=c.add_paragraph(); q.paragraph_format.space_after=Pt(1); runs(q,ln,8.5)
    c.width=Cm(TEXTW)
    sp=doc.add_paragraph(); sp.paragraph_format.space_after=Pt(2)
