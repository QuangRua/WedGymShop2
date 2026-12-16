import argparse
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


BASE = Path(__file__).parent
SOURCE = BASE / "Kich_ban_thuyet_trinh_toan_bo_du_an.md"
OUTPUT = BASE / "Kich_ban_thuyet_trinh_toan_bo_du_an.docx"


def clean(text):
    return text.replace("**", "").replace("`", "").strip()


def build(source=SOURCE, output=OUTPUT):
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.7)
    section.right_margin = Cm(2.2)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(13)
    normal.paragraph_format.line_spacing = 1.3

    lines = source.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        line = raw.strip()
        if not line or line == "---":
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|---"):
            headers = [clean(x) for x in line.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([clean(x) for x in lines[i].strip().strip("|").split("|")])
                i += 1
            table = doc.add_table(rows=1, cols=len(headers))
            table.style = "Table Grid"
            for j, value in enumerate(headers):
                table.rows[0].cells[j].text = value
                for r in table.rows[0].cells[j].paragraphs[0].runs:
                    r.bold = True
            for row in rows:
                cells = table.add_row().cells
                for j, value in enumerate(row[:len(cells)]):
                    cells[j].text = value
            doc.add_paragraph()
            continue
        if line.startswith("# "):
            p = doc.add_heading(clean(line[2:]), 0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif line.startswith("## "):
            doc.add_heading(clean(line[3:]), 1)
        elif line.startswith("### "):
            doc.add_heading(clean(line[4:]), 2)
        elif line.startswith("- "):
            doc.add_paragraph(clean(line[2:]), style="List Bullet")
        elif len(line) > 3 and line[0].isdigit() and ". " in line[:4]:
            doc.add_paragraph(clean(line.split(". ", 1)[1]), style="List Number")
        elif line.startswith("> "):
            p = doc.add_paragraph(clean(line[2:]))
            p.paragraph_format.left_indent = Cm(1)
            for r in p.runs:
                r.italic = True
        else:
            p = doc.add_paragraph(clean(line))
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(6)
        i += 1

    doc.core_properties.title = "Kịch bản thuyết trình toàn bộ dự án Gym Management System"
    doc.core_properties.author = "Nhóm Gym Management System"
    doc.save(output)
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", nargs="?", type=Path, default=SOURCE)
    parser.add_argument("output", nargs="?", type=Path, default=OUTPUT)
    args = parser.parse_args()
    build(args.source, args.output)
