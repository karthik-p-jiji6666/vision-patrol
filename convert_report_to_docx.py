from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import html
import re


WORKSPACE = Path(r"d:\vision-patrol")
SOURCE = WORKSPACE / "Vision_Patrol_Project_Report.md"
OUTPUT = WORKSPACE / "Vision_Patrol_Project_Report.docx"


PAGE_BREAK_SECTIONS = {
    "DECLARATION",
    "ACKNOWLEDGEMENTS",
    "ABSTRACT",
    "CONTENTS",
    "CHAPTER 1: INTRODUCTION",
    "CHAPTER 2: LITERATURE REVIEW",
    "CHAPTER 3: CONCEPTUAL STUDY / SEMINAR WORK",
    "CHAPTER 4: RESULTS AND DISCUSSION",
    "CHAPTER 5: CONCLUSION AND FUTURE SCOPE",
    "PROFESSIONAL PROFILE AND REPOSITORY DETAILS",
    "REFERENCES",
    "APPENDICES",
}


def esc(text):
    return html.escape(text, quote=False)


def run(text, bold=False, size=24):
    bold_xml = "<w:b/>" if bold else ""
    preserve = ' xml:space="preserve"' if text.startswith(" ") or text.endswith(" ") else ""
    return (
        "<w:r><w:rPr>"
        "<w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\"/>"
        f"{bold_xml}<w:sz w:val=\"{size}\"/><w:szCs w:val=\"{size}\"/>"
        f"</w:rPr><w:t{preserve}>{esc(text)}</w:t></w:r>"
    )


def runs_from_markdown(text, size=24):
    parts = re.split(r"(\*\*.*?\*\*|`.*?`)", text)
    xml = []
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            xml.append(run(part[2:-2], bold=True, size=size))
        elif part.startswith("`") and part.endswith("`"):
            xml.append(run(part[1:-1], size=size))
        else:
            xml.append(run(part, size=size))
    return "".join(xml)


def paragraph(text="", align="both", bold=False, size=24, style=None):
    jc = f"<w:jc w:val=\"{align}\"/>" if align else ""
    pstyle = f"<w:pStyle w:val=\"{style}\"/>" if style else ""
    spacing = "<w:spacing w:after=\"120\" w:line=\"360\" w:lineRule=\"auto\"/>"
    return f"<w:p><w:pPr>{pstyle}{jc}{spacing}</w:pPr>{runs_from_markdown(text, size) if not bold else run(text, True, size)}</w:p>"


def heading(text, level):
    align = "center" if level == 1 else "left"
    size = 28 if level == 1 else 24
    return paragraph(text, align=align, bold=True, size=size)


def page_break():
    return "<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>"


def bullet(text):
    return paragraph(f"• {text}", align="left", size=24)


def number_item(text, number):
    return paragraph(f"{number}. {text}", align="left", size=24)


def table(rows):
    col_count = max(len(row) for row in rows)
    xml = [
        "<w:tbl>",
        "<w:tblPr><w:tblStyle w:val=\"TableGrid\"/><w:tblW w:w=\"0\" w:type=\"auto\"/>"
        "<w:tblBorders><w:top w:val=\"single\" w:sz=\"4\"/><w:left w:val=\"single\" w:sz=\"4\"/>"
        "<w:bottom w:val=\"single\" w:sz=\"4\"/><w:right w:val=\"single\" w:sz=\"4\"/>"
        "<w:insideH w:val=\"single\" w:sz=\"4\"/><w:insideV w:val=\"single\" w:sz=\"4\"/></w:tblBorders></w:tblPr>",
    ]
    for row_index, row in enumerate(rows):
        xml.append("<w:tr>")
        for cell in row + [""] * (col_count - len(row)):
            xml.append("<w:tc><w:tcPr><w:tcW w:w=\"2400\" w:type=\"dxa\"/></w:tcPr>")
            xml.append(paragraph(cell, align="left", bold=row_index == 0, size=22))
            xml.append("</w:tc>")
        xml.append("</w:tr>")
    xml.append("</w:tbl>")
    xml.append(paragraph(""))
    return "".join(xml)


def document_xml(body):
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {''.join(body)}
    <w:sectPr>
      <w:pgSz w:w="11907" w:h="16840"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1800" w:header="720" w:footer="720" w:gutter="0"/>
      <w:cols w:space="720"/>
      <w:docGrid w:linePitch="360"/>
    </w:sectPr>
  </w:body>
</w:document>"""


def content_types_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>"""


def rels_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""


def core_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>Vision Patrol Project Report</dc:title>
  <dc:creator>Codex</dc:creator>
  <cp:lastModifiedBy>Codex</cp:lastModifiedBy>
</cp:coreProperties>"""


def app_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Microsoft Word</Application>
</Properties>"""


def convert():
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    body = []
    paragraph_buffer = []
    table_rows = []
    in_code = False
    code_lines = []
    number_counter = 1

    def flush_paragraph():
        nonlocal paragraph_buffer
        if paragraph_buffer:
            body.append(paragraph(" ".join(line.strip() for line in paragraph_buffer).strip()))
            paragraph_buffer = []

    def flush_table():
        nonlocal table_rows
        if table_rows:
            body.append(table(table_rows))
            table_rows = []

    for raw in lines:
        line = raw.rstrip()

        if line.startswith("```"):
            flush_paragraph()
            flush_table()
            if in_code:
                body.append(paragraph("\n".join(code_lines), align="left", size=20))
                in_code = False
                code_lines = []
            else:
                in_code = True
            continue

        if in_code:
            code_lines.append(line)
            continue

        if line.strip() == "---":
            flush_paragraph()
            flush_table()
            number_counter = 1
            continue

        if line.startswith("|") and line.endswith("|"):
            flush_paragraph()
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                table_rows.append(cells)
            continue

        if table_rows:
            flush_table()

        if not line.strip():
            flush_paragraph()
            number_counter = 1
            continue

        match = re.match(r"^(#{1,3})\s+(.*)$", line)
        if match:
            flush_paragraph()
            text = match.group(2).strip()
            if text in PAGE_BREAK_SECTIONS and body:
                body.append(page_break())
            body.append(heading(text, len(match.group(1))))
            number_counter = 1
            continue

        match = re.match(r"^[-*]\s+(.*)$", line)
        if match:
            flush_paragraph()
            body.append(bullet(match.group(1)))
            continue

        match = re.match(r"^(\d+)\.\s+(.*)$", line)
        if match:
            flush_paragraph()
            body.append(number_item(match.group(2), number_counter))
            number_counter += 1
            continue

        paragraph_buffer.append(line)

    flush_paragraph()
    flush_table()

    with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as docx:
        docx.writestr("[Content_Types].xml", content_types_xml())
        docx.writestr("_rels/.rels", rels_xml())
        docx.writestr("docProps/core.xml", core_xml())
        docx.writestr("docProps/app.xml", app_xml())
        docx.writestr("word/document.xml", document_xml(body))

    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    convert()
