#!/usr/bin/env python3
"""通用需求文档 md→docx 转换器

用法: python3 gen_docx.py <input.md> [output.docx]
如果不指定 output，自动替换 .md 为 .docx
"""

import sys
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml


def setup_styles(doc):
    style = doc.styles['Normal']
    style.font.name = 'Noto Serif CJK SC'
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Serif CJK SC')
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

    for level, size in [('Heading 1', 16), ('Heading 2', 14), ('Heading 3', 12)]:
        h = doc.styles[level]
        h.font.name = 'Noto Sans CJK SC'
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0x2E, 0x50, 0x90)
        h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(6)


def add_cn_run(para, text, font_name='Noto Serif CJK SC', size=12, bold=False, color=None):
    run = para.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    if color:
        run.font.color.rgb = color
    return run


def add_table_from_md(doc, header_line, rows_lines):
    """Parse markdown table and add to doc."""
    def parse_row(line):
        return [cell.strip() for cell in line.strip('|').split('|')]

    headers = parse_row(header_line)
    rows = [parse_row(line) for line in rows_lines]

    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        add_cn_run(p, h, 'Noto Sans CJK SC', 11, bold=True)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="2E5090" w:val="clear"/>')
        cell._tc.get_or_add_tcPr().append(shading)
        for run in p.runs:
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            if ci < len(table.columns):
                cell = table.rows[ri + 1].cells[ci]
                cell.text = ''
                p = cell.paragraphs[0]
                add_cn_run(p, val, size=10)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    return table


def md_to_docx(md_path, docx_path):
    md_text = Path(md_path).read_text(encoding='utf-8')
    lines = md_text.split('\n')

    doc = Document()
    setup_styles(doc)

    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    for margin in ['left_margin', 'right_margin', 'top_margin', 'bottom_margin']:
        setattr(section, margin, Cm(2.5))

    in_code_block = False
    code_lines = []
    in_table = False
    table_header = ''
    table_rows = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # Code block
        if line.strip().startswith('```'):
            if in_code_block:
                # End code block
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.8)
                code_text = '\n'.join(code_lines)
                run = p.add_run(code_text)
                run.font.name = 'Courier New'
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
                shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F5F5F5" w:val="clear"/>')
                run.element.get_or_add_rPr().append(shading)
                code_lines = []
                in_code_block = False
            else:
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Table
        if '|' in line and line.strip().startswith('|'):
            if not in_table:
                in_table = True
                table_header = line
                table_rows = []
            elif re.match(r'^[\s|:-]+$', line):
                pass  # separator
            else:
                table_rows.append(line)
            i += 1
            # Check if next line is still table
            if i >= len(lines) or '|' not in lines[i] or not lines[i].strip().startswith('|'):
                add_table_from_md(doc, table_header, table_rows)
                in_table = False
            continue

        # Headings
        if line.startswith('# ') and not line.startswith('## '):
            # Title
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(30)
            add_cn_run(p, line[2:].strip(), 'Noto Sans CJK SC', 22, bold=True,
                      color=RGBColor(0x2E, 0x50, 0x90))
            i += 1
            continue

        if line.startswith('## '):
            doc.add_heading(line[3:].strip(), level=1)
            i += 1
            continue

        if line.startswith('### '):
            doc.add_heading(line[4:].strip(), level=2)
            i += 1
            continue

        # Metadata (> **key**: value)
        if line.startswith('> **'):
            text = line[2:].strip()
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            add_cn_run(p, text, size=11)
            i += 1
            continue

        # Quote (> text)
        if line.startswith('> '):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            add_cn_run(p, line[2:].strip(), size=10, color=RGBColor(0x66, 0x66, 0x66))
            i += 1
            continue

        # Bold section title (**xxx**)
        if line.startswith('**') and line.endswith('**') and len(line) > 4:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            text = line.strip('*').strip()
            add_cn_run(p, text, 'Noto Sans CJK SC', 12, bold=True,
                      color=RGBColor(0x2E, 0x50, 0x90))
            i += 1
            continue

        # Horizontal rule
        if line.strip() == '---':
            i += 1
            continue

        # Empty line
        if not line.strip():
            i += 1
            continue

        # List items
        if line.strip().startswith('- ') or line.strip().startswith('* '):
            text = re.sub(r'^[\s]*[-*]\s+', '', line)
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)  # strip bold markers
            p = doc.add_paragraph(style='List Bullet')
            add_cn_run(p, text, size=11)
            i += 1
            continue

        if re.match(r'^\d+\.\s', line.strip()):
            text = re.sub(r'^\d+\.\s+', '', line.strip())
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            p = doc.add_paragraph(style='List Number')
            add_cn_run(p, text, size=11)
            i += 1
            continue

        # Normal paragraph
        text = line.strip()
        if text:
            text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
            text = re.sub(r'`([^`]+)`', r'\1', text)
            doc.add_paragraph(text)

        i += 1

    doc.save(docx_path)
    print(f'Done: {docx_path}')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python3 gen_docx.py <input.md> [output.docx]')
        sys.exit(1)

    md_file = sys.argv[1]
    if len(sys.argv) >= 3:
        docx_file = sys.argv[2]
    else:
        docx_file = str(Path(md_file).with_suffix('.docx'))

    md_to_docx(md_file, docx_file)
