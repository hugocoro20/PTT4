# ---------------------------------------------------------------- utilidades
def runs_text(p): return ''.join(r.text for r in p.runs)

def set_text(p, text):
    """Sustituye el texto conservando el formato del primer run; si el primer run es
    un prefijo en negrita (p. ej. 'Modelo 1:') y el nuevo texto empieza igual, lo conserva."""
    rs = p.runs
    if not rs:
        p.add_run(text); return
    keep = 0
    if len(rs) > 1 and rs[0].bold and text.startswith(rs[0].text) and rs[0].text.strip():
        keep = 1
        rest = text[len(rs[0].text):]
        rs[1].text = rest
        for r in rs[2:]: r._r.getparent().remove(r._r)
        return
    rs[0].text = text
    for r in rs[1:]: r._r.getparent().remove(r._r)

def find(start, nth=0):
    hits = [p for p in d.paragraphs if p.text.startswith(start)]
    if len(hits) <= nth: raise KeyError(start)
    return hits[nth]

def rw(start, text): set_text(find(start), text)

def delete(start):
    p = find(start); p._p.getparent().remove(p._p)

def insert_after(p, text):
    new = copy.deepcopy(p._p); p._p.addnext(new)
    from docx.text.paragraph import Paragraph
    np_ = Paragraph(new, p._parent); set_text(np_, text); return np_

def fill_table(t, rows):
    """rows: lista de listas para las filas de datos (la fila 0 es cabecera)."""
    need = len(rows) + 1
    while len(t.rows) > need: t._tbl.remove(t.rows[-1]._tr)
    while len(t.rows) < need: t._tbl.append(copy.deepcopy(t.rows[-1]._tr))
    for i, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            cell = t.rows[i].cells[j]
            ps = cell.paragraphs
            set_text(ps[0], val)
            for extra in ps[1:]: extra._p.getparent().remove(extra._p)

def all_paragraphs():
    for p in d.paragraphs: yield p
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield p
    for s in d.sections:
        for part in (s.header, s.first_page_header, s.footer, s.first_page_footer):
            for p in part.paragraphs: yield p
            for t in part.tables:
                for r in t.rows:
                    for c in r.cells:
                        for p in c.paragraphs: yield p

