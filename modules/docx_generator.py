"""
Business Plan DOCX Generator for ShopMind AI
DigiBoost AI-Automator Challenge 2026
"""

import os
from datetime import datetime
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

from modules.executive_summary import get_executive_summary_data
from modules.ai_solution import get_ai_solution_data
from modules.market_analysis import get_market_analysis_data
from modules.implementation_plan import get_implementation_plan_data
from modules.financial_model import get_financial_model_data


# ─── Color Palette ────────────────────────────────────────────────────────────
PRIMARY   = RGBColor(0x4F, 0x46, 0xE5)   # Indigo
SECONDARY = RGBColor(0x05, 0x96, 0x69)   # Emerald
ACCENT    = RGBColor(0xDC, 0x26, 0x26)   # Red
DARK      = RGBColor(0x1E, 0x1B, 0x4B)   # Deep Navy
LIGHT_BG  = RGBColor(0xF0, 0xF4, 0xFF)   # Light Indigo
GRAY      = RGBColor(0x6B, 0x72, 0x80)   # Gray
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
BLACK     = RGBColor(0x00, 0x00, 0x00)


# ─── Helpers ──────────────────────────────────────────────────────────────────

def hex_to_rgb_str(color: RGBColor) -> str:
    return f"{color[0]:02X}{color[1]:02X}{color[2]:02X}"

def set_cell_bg(cell, hex_color: str):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ['top', 'left', 'bottom', 'right']:
        props = kwargs.get(side, {})
        if props:
            border = OxmlElement(f'w:{side}')
            border.set(qn('w:val'), props.get('val', 'single'))
            border.set(qn('w:sz'), str(props.get('sz', 4)))
            border.set(qn('w:space'), '0')
            border.set(qn('w:color'), props.get('color', '000000'))
            tcBorders.append(border)
    tcPr.append(tcBorders)

def add_run(paragraph, text, bold=False, italic=False, color=None, size=None, font=None):
    run = paragraph.add_run(text)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    if size:
        run.font.size = Pt(size)
    if font:
        run.font.name = font
    return run

def add_paragraph(doc, text='', alignment=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6):
    p = doc.add_paragraph()
    p.alignment = alignment
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        p.add_run(text)
    return p

def add_section_divider(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '4F46E5')
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_heading(doc, text, level=1, color=None):
    """Add a styled heading."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = True
    if level == 1:
        run.font.size = Pt(20)
        run.font.color.rgb = color or DARK
    elif level == 2:
        run.font.size = Pt(15)
        run.font.color.rgb = color or PRIMARY
    elif level == 3:
        run.font.size = Pt(12)
        run.font.color.rgb = color or DARK
    run.font.name = 'Calibri'
    return p


def add_bullet(doc, text, indent=0.3, color=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.font.size = Pt(10.5)
    run.font.name = 'Calibri'
    if color:
        run.font.color.rgb = color
    return p


def add_kpi_table(doc, metrics):
    """Adds a row of KPI metric boxes."""
    n = len(metrics)
    table = doc.add_table(rows=2, cols=n)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_width = Inches(6.0 / n)

    for i, m in enumerate(metrics):
        # Value row
        cell_v = table.rows[0].cells[i]
        cell_v.width = col_width
        set_cell_bg(cell_v, hex_to_rgb_str(PRIMARY))
        p = cell_v.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(m['value'])
        r.bold = True
        r.font.size = Pt(22)
        r.font.color.rgb = WHITE
        r.font.name = 'Calibri'

        # Label row
        cell_l = table.rows[1].cells[i]
        cell_l.width = col_width
        set_cell_bg(cell_l, hex_to_rgb_str(DARK))
        p2 = cell_l.paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(3)
        p2.paragraph_format.space_after = Pt(6)
        r2 = p2.add_run(m['label'])
        r2.bold = True
        r2.font.size = Pt(9)
        r2.font.color.rgb = WHITE
        r2.font.name = 'Calibri'
        p3 = cell_l.add_paragraph()
        p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p3.paragraph_format.space_before = Pt(0)
        p3.paragraph_format.space_after = Pt(6)
        r3 = p3.add_run(m['desc'])
        r3.font.size = Pt(8)
        r3.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)
        r3.font.name = 'Calibri'


# ─── Cover Page ───────────────────────────────────────────────────────────────

def build_cover_page(doc, participant_name: str):
    # Big colored header block (simulated with a table)
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_bg(cell, hex_to_rgb_str(DARK))
    
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("DigiBoost AI-Automator Challenge 2026")
    r.bold = True; r.font.size = Pt(11); r.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE); r.font.name = 'Calibri'
    
    p2 = cell.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(4)
    p2.paragraph_format.space_after = Pt(4)
    r2 = p2.add_run("SHOPMIND AI")
    r2.bold = True; r2.font.size = Pt(34); r2.font.color.rgb = WHITE; r2.font.name = 'Calibri'
    
    p3 = cell.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_before = Pt(4)
    p3.paragraph_format.space_after = Pt(10)
    r3 = p3.add_run("Automate. Personalize. Grow.")
    r3.italic = True; r3.font.size = Pt(14); r3.font.color.rgb = RGBColor(0x99, 0xF6, 0xE4); r3.font.name = 'Calibri'
    
    p4 = cell.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p4.paragraph_format.space_before = Pt(4)
    p4.paragraph_format.space_after = Pt(20)
    r4 = p4.add_run("AI-Powered E-Commerce Automation Platform")
    r4.font.size = Pt(12); r4.font.color.rgb = RGBColor(0xE0, 0xE7, 0xFF); r4.font.name = 'Calibri'
    
    doc.add_paragraph()
    
    # Info table
    info_table = doc.add_table(rows=4, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_data = [
        ("Participant", participant_name),
        ("Track", "E-Commerce — Sales, Customer Support & Inventory"),
        ("Date", "March 23, 2026"),
        ("Event", "DigiBoost LaunchPad 2026"),
    ]
    for i, (label, value) in enumerate(info_data):
        row = info_table.rows[i]
        lc = row.cells[0]
        vc = row.cells[1]
        lc.width = Inches(2.0)
        vc.width = Inches(4.5)
        bg = "F0F4FF" if i % 2 == 0 else "FFFFFF"
        set_cell_bg(lc, "4F46E5")
        set_cell_bg(vc, bg)
        lp = lc.paragraphs[0]
        lp.paragraph_format.space_before = Pt(5)
        lp.paragraph_format.space_after = Pt(5)
        lr = lp.add_run(label)
        lr.bold = True; lr.font.size = Pt(10); lr.font.color.rgb = WHITE; lr.font.name = 'Calibri'
        vp = vc.paragraphs[0]
        vp.paragraph_format.space_before = Pt(5)
        vp.paragraph_format.space_after = Pt(5)
        vr = vp.add_run(value)
        vr.font.size = Pt(10); vr.font.color.rgb = DARK; vr.font.name = 'Calibri'
    
    doc.add_page_break()


# ─── Table of Contents ────────────────────────────────────────────────────────

def build_toc(doc):
    add_heading(doc, "Table of Contents", level=1, color=DARK)
    add_section_divider(doc)
    doc.add_paragraph()
    
    toc_items = [
        ("1", "Executive Summary", "3"),
        ("2", "AI Solution & Tech Stack", "5"),
        ("3", "Market Analysis", "8"),
        ("4", "Implementation Plan", "11"),
        ("5", "Financial Model / ROI", "14"),
    ]
    for num, title, page in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        r1 = p.add_run(f"{num}.  ")
        r1.bold = True; r1.font.size = Pt(11); r1.font.color.rgb = PRIMARY; r1.font.name = 'Calibri'
        r2 = p.add_run(title)
        r2.font.size = Pt(11); r2.font.color.rgb = DARK; r2.font.name = 'Calibri'
        r3 = p.add_run(f"  {'.' * (55 - len(title))}  {page}")
        r3.font.size = Pt(11); r3.font.color.rgb = GRAY; r3.font.name = 'Calibri'
    
    doc.add_page_break()


# ─── Module 1: Executive Summary ─────────────────────────────────────────────

def build_executive_summary(doc):
    d = get_executive_summary_data()
    
    # Section header banner
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = banner.cell(0, 0)
    set_cell_bg(c, hex_to_rgb_str(PRIMARY))
    bp = c.paragraphs[0]
    bp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    bp.paragraph_format.space_before = Pt(8)
    bp.paragraph_format.space_after = Pt(8)
    br = bp.add_run("MODULE 1  |  EXECUTIVE SUMMARY")
    br.bold = True; br.font.size = Pt(13); br.font.color.rgb = WHITE; br.font.name = 'Calibri'
    
    doc.add_paragraph()
    
    # KPI metrics
    add_kpi_table(doc, d['key_metrics'])
    doc.add_paragraph()
    
    # Problem section
    add_heading(doc, "1.1  The Problem We're Solving", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(d['problem']['description'])
    r.font.size = Pt(10.5); r.font.name = 'Calibri'; r.font.color.rgb = DARK
    
    for point in d['problem']['pain_points']:
        add_bullet(doc, point)
    
    doc.add_paragraph()
    
    # Solution section
    add_heading(doc, "1.2  Our AI Solution", level=2)
    p2 = doc.add_paragraph()
    r2 = p2.add_run(d['solution']['description'])
    r2.font.size = Pt(10.5); r2.font.name = 'Calibri'; r2.font.color.rgb = DARK
    
    for h in d['solution']['highlights']:
        add_bullet(doc, h, color=SECONDARY)
    
    doc.add_paragraph()
    
    # Target users table
    add_heading(doc, "1.3  Who Will Use ShopMind AI?", level=2)
    
    seg_table = doc.add_table(rows=1, cols=3)
    seg_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ['Customer Segment', 'Revenue Range', 'Primary Pain Point']
    header_row = seg_table.rows[0]
    widths = [Inches(2.2), Inches(1.8), Inches(2.5)]
    for i, h in enumerate(headers):
        cell = header_row.cells[i]
        cell.width = widths[i]
        set_cell_bg(cell, hex_to_rgb_str(DARK))
        hp = cell.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_before = Pt(5)
        hp.paragraph_format.space_after = Pt(5)
        hr = hp.add_run(h)
        hr.bold = True; hr.font.size = Pt(9.5); hr.font.color.rgb = WHITE; hr.font.name = 'Calibri'
    
    for idx, seg in enumerate(d['target_users']['segments']):
        row = seg_table.add_row()
        bg = "F0F4FF" if idx % 2 == 0 else "FFFFFF"
        data = [seg['name'], seg['revenue'], seg['pain']]
        for ci, val in enumerate(data):
            cell = row.cells[ci]
            cell.width = widths[ci]
            set_cell_bg(cell, bg)
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(4)
            cp.paragraph_format.space_after = Pt(4)
            cr = cp.add_run(val)
            cr.font.size = Pt(10); cr.font.name = 'Calibri'; cr.font.color.rgb = DARK
    
    doc.add_page_break()


# ─── Module 2: AI Solution ────────────────────────────────────────────────────

def build_ai_solution(doc):
    d = get_ai_solution_data()
    
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = banner.cell(0, 0)
    set_cell_bg(c, "1E1B4B")
    bp = c.paragraphs[0]
    bp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    bp.paragraph_format.space_before = Pt(8)
    bp.paragraph_format.space_after = Pt(8)
    br = bp.add_run("MODULE 2  |  AI SOLUTION & TECH STACK")
    br.bold = True; br.font.size = Pt(13); br.font.color.rgb = WHITE; br.font.name = 'Calibri'
    
    doc.add_paragraph()
    
    p_intro = doc.add_paragraph()
    r = p_intro.add_run(d['overview'])
    r.font.size = Pt(10.5); r.font.name = 'Calibri'; r.font.color.rgb = DARK
    p_intro.paragraph_format.space_after = Pt(10)
    
    # Three AI pillars
    for pillar in d['pillars']:
        # Pillar header
        ph_table = doc.add_table(rows=1, cols=1)
        ph_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        pc = ph_table.cell(0, 0)
        color_hex = pillar['color'].replace('#', '')
        set_cell_bg(pc, color_hex)
        pp = pc.paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pp.paragraph_format.space_before = Pt(6)
        pp.paragraph_format.space_after = Pt(6)
        pr = pp.add_run(f"  {pillar['icon']}  Pillar {pillar['id']}: {pillar['name']}")
        pr.bold = True; pr.font.size = Pt(12); pr.font.color.rgb = WHITE; pr.font.name = 'Calibri'
        
        doc.add_paragraph()
        
        # Description
        desc_p = doc.add_paragraph()
        desc_r = desc_p.add_run(pillar['description'])
        desc_r.font.size = Pt(10.5); desc_r.font.name = 'Calibri'
        
        # Two-column: Tools + Steps
        detail_table = doc.add_table(rows=1, cols=2)
        detail_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        lc = detail_table.rows[0].cells[0]
        rc = detail_table.rows[0].cells[1]
        lc.width = Inches(3.0)
        rc.width = Inches(3.5)
        set_cell_bg(lc, "F0F4FF")
        set_cell_bg(rc, "FFFFFF")
        
        lp = lc.paragraphs[0]
        lp.paragraph_format.space_before = Pt(6)
        lr = lp.add_run("Tools & Technologies")
        lr.bold = True; lr.font.size = Pt(10); lr.font.color.rgb = PRIMARY; lr.font.name = 'Calibri'
        for tool in pillar['tools']:
            tp = lc.add_paragraph()
            tp.paragraph_format.left_indent = Inches(0.15)
            tp.paragraph_format.space_before = Pt(2)
            tp.paragraph_format.space_after = Pt(2)
            tr = tp.add_run(f"→  {tool}")
            tr.font.size = Pt(9.5); tr.font.name = 'Calibri'; tr.font.color.rgb = DARK
        
        rp = rc.paragraphs[0]
        rp.paragraph_format.space_before = Pt(6)
        rr = rp.add_run("Step-by-Step Workflow")
        rr.bold = True; rr.font.size = Pt(10); rr.font.color.rgb = SECONDARY; rr.font.name = 'Calibri'
        for j, step in enumerate(pillar['steps'], 1):
            sp = rc.add_paragraph()
            sp.paragraph_format.left_indent = Inches(0.15)
            sp.paragraph_format.space_before = Pt(2)
            sp.paragraph_format.space_after = Pt(2)
            sr = sp.add_run(f"{j}.  {step}")
            sr.font.size = Pt(9.5); sr.font.name = 'Calibri'; sr.font.color.rgb = DARK
        
        doc.add_paragraph()
    
    # Tech Stack Summary
    add_heading(doc, "2.4  Complete Technology Stack", level=2)
    
    ts = d['tech_stack']
    categories = [
        ("AI & Machine Learning", ts['ai_ml'], "4F46E5"),
        ("Backend & APIs", ts['backend'], "059669"),
        ("Databases & Storage", ts['database'], "DC2626"),
        ("Infrastructure", ts['infrastructure'], "D97706"),
        ("3rd Party Integrations", ts['integrations'], "7C3AED"),
    ]
    
    ts_table = doc.add_table(rows=len(categories), cols=2)
    ts_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (cat, tools, color) in enumerate(categories):
        lc = ts_table.rows[i].cells[0]
        rc = ts_table.rows[i].cells[1]
        lc.width = Inches(2.0)
        rc.width = Inches(4.5)
        set_cell_bg(lc, color)
        set_cell_bg(rc, "F9FAFB" if i % 2 == 0 else "FFFFFF")
        lp = lc.paragraphs[0]
        lp.paragraph_format.space_before = Pt(5)
        lp.paragraph_format.space_after = Pt(5)
        lr = lp.add_run(cat)
        lr.bold = True; lr.font.size = Pt(9.5); lr.font.color.rgb = WHITE; lr.font.name = 'Calibri'
        rp = rc.paragraphs[0]
        rp.paragraph_format.space_before = Pt(5)
        rp.paragraph_format.space_after = Pt(5)
        rr = rp.add_run("  |  ".join(tools))
        rr.font.size = Pt(9.5); rr.font.name = 'Calibri'; rr.font.color.rgb = DARK
    
    doc.add_page_break()


# ─── Module 3: Market Analysis ────────────────────────────────────────────────

def build_market_analysis(doc):
    d = get_market_analysis_data()
    
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = banner.cell(0, 0)
    set_cell_bg(c, hex_to_rgb_str(SECONDARY))
    bp = c.paragraphs[0]
    bp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    bp.paragraph_format.space_before = Pt(8)
    bp.paragraph_format.space_after = Pt(8)
    br = bp.add_run("MODULE 3  |  MARKET ANALYSIS")
    br.bold = True; br.font.size = Pt(13); br.font.color.rgb = WHITE; br.font.name = 'Calibri'
    
    doc.add_paragraph()
    
    # Market overview KPIs
    mo = d['market_overview']
    kpis = [
        {"value": mo['global_ecommerce'], "label": "Global E-Commerce", "desc": "market size 2024"},
        {"value": mo['ai_ecommerce_market'], "label": "AI in E-Commerce", "desc": "projected by 2032"},
        {"value": mo['cagr'], "label": "Growth Rate", "desc": "compound annual"},
        {"value": mo['sme_count'], "label": "SME Stores", "desc": "globally (potential TAM)"},
    ]
    add_kpi_table(doc, kpis)
    doc.add_paragraph()
    
    # TAM/SAM/SOM
    add_heading(doc, "3.1  Market Size — TAM / SAM / SOM", level=2)
    
    tsm = d['tam_sam_som']
    tsm_table = doc.add_table(rows=1, cols=3)
    tsm_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    colors_tsm = ["4F46E5", "059669", "DC2626"]
    labels_tsm = ["TAM", "SAM", "SOM"]
    for i, key in enumerate(["TAM", "SAM", "SOM"]):
        cell = tsm_table.rows[0].cells[i]
        cell.width = Inches(2.2)
        set_cell_bg(cell, colors_tsm[i])
        p1 = cell.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_before = Pt(8)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(labels_tsm[i])
        r1.bold = True; r1.font.size = Pt(14); r1.font.color.rgb = WHITE; r1.font.name = 'Calibri'
        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(2)
        r2 = p2.add_run(tsm[key]['value'])
        r2.bold = True; r2.font.size = Pt(18); r2.font.color.rgb = WHITE; r2.font.name = 'Calibri'
        p3 = cell.add_paragraph()
        p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p3.paragraph_format.space_before = Pt(2)
        p3.paragraph_format.space_after = Pt(10)
        r3 = p3.add_run(tsm[key]['desc'])
        r3.font.size = Pt(8.5); r3.font.color.rgb = RGBColor(0xE0, 0xE7, 0xFF); r3.font.name = 'Calibri'
    
    doc.add_paragraph()
    
    # Customer segments table
    add_heading(doc, "3.2  Target Customer Segments", level=2)
    
    seg_table = doc.add_table(rows=1, cols=5)
    seg_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    seg_headers = ['Segment', 'Size', 'Revenue', 'Key Pain', 'Monthly Price']
    seg_widths = [Inches(1.5), Inches(1.0), Inches(1.3), Inches(2.0), Inches(1.2)]
    for i, h in enumerate(seg_headers):
        cell = seg_table.rows[0].cells[i]
        cell.width = seg_widths[i]
        set_cell_bg(cell, hex_to_rgb_str(DARK))
        hp = cell.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_before = Pt(4)
        hp.paragraph_format.space_after = Pt(4)
        hr = hp.add_run(h)
        hr.bold = True; hr.font.size = Pt(9); hr.font.color.rgb = WHITE; hr.font.name = 'Calibri'
    
    for idx, seg in enumerate(d['target_customers']):
        row = seg_table.add_row()
        bg = "F0F4FF" if idx % 2 == 0 else "FFFFFF"
        values = [
            seg['segment'], seg['size'], seg['revenue_range'],
            seg['pain_points'][0], seg['willingness_to_pay']
        ]
        for ci, val in enumerate(values):
            cell = row.cells[ci]
            cell.width = seg_widths[ci]
            set_cell_bg(cell, bg)
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(4)
            cp.paragraph_format.space_after = Pt(4)
            cr = cp.add_run(val)
            cr.font.size = Pt(9); cr.font.name = 'Calibri'; cr.font.color.rgb = DARK
    
    doc.add_paragraph()
    
    # Competitive analysis
    add_heading(doc, "3.3  Competitive Analysis", level=2)
    
    comp_table = doc.add_table(rows=1, cols=4)
    comp_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    comp_headers = ['Competitor', 'Key Strength', 'Key Weakness', 'Starting Price']
    comp_widths = [Inches(1.6), Inches(2.0), Inches(2.0), Inches(1.0)]
    for i, h in enumerate(comp_headers):
        cell = comp_table.rows[0].cells[i]
        cell.width = comp_widths[i]
        set_cell_bg(cell, hex_to_rgb_str(SECONDARY))
        hp = cell.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_before = Pt(4)
        hp.paragraph_format.space_after = Pt(4)
        hr = hp.add_run(h)
        hr.bold = True; hr.font.size = Pt(9.5); hr.font.color.rgb = WHITE; hr.font.name = 'Calibri'
    
    for idx, comp in enumerate(d['competitors']):
        row = comp_table.add_row()
        is_us = comp['name'] == 'ShopMind AI'
        bg = "ECFDF5" if is_us else ("F9FAFB" if idx % 2 == 0 else "FFFFFF")
        values = [comp['name'], comp['strength'], comp['weakness'], comp['price']]
        for ci, val in enumerate(values):
            cell = row.cells[ci]
            cell.width = comp_widths[ci]
            set_cell_bg(cell, bg)
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(4)
            cp.paragraph_format.space_after = Pt(4)
            cr = cp.add_run(val)
            cr.font.size = Pt(9.5); cr.font.name = 'Calibri'
            cr.font.color.rgb = SECONDARY if is_us else DARK
            cr.bold = is_us
    
    doc.add_paragraph()
    
    # Why Now
    add_heading(doc, "3.4  Why Now? Market Timing", level=2)
    for point in d['why_now']:
        add_bullet(doc, point)
    
    doc.add_page_break()


# ─── Module 4: Implementation Plan ───────────────────────────────────────────

def build_implementation_plan(doc):
    d = get_implementation_plan_data()
    
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = banner.cell(0, 0)
    set_cell_bg(c, "7C3AED")
    bp = c.paragraphs[0]
    bp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    bp.paragraph_format.space_before = Pt(8)
    bp.paragraph_format.space_after = Pt(8)
    br = bp.add_run("MODULE 4  |  IMPLEMENTATION PLAN")
    br.bold = True; br.font.size = Pt(13); br.font.color.rgb = WHITE; br.font.name = 'Calibri'
    
    doc.add_paragraph()
    p_intro = doc.add_paragraph()
    r = p_intro.add_run(d['overview'])
    r.font.size = Pt(10.5); r.font.name = 'Calibri'; r.font.color.rgb = DARK
    p_intro.paragraph_format.space_after = Pt(10)
    
    # Phases
    for phase in d['phases']:
        ph_color = phase['color'].replace('#', '')
        
        ph_table = doc.add_table(rows=1, cols=1)
        ph_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        pc = ph_table.cell(0, 0)
        set_cell_bg(pc, ph_color)
        pp = pc.paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pp.paragraph_format.space_before = Pt(6)
        pp.paragraph_format.space_after = Pt(6)
        pr = pp.add_run(f"  {phase['name']}  ({phase['duration']})")
        pr.bold = True; pr.font.size = Pt(12); pr.font.color.rgb = WHITE; pr.font.name = 'Calibri'
        
        doc.add_paragraph()
        
        goal_p = doc.add_paragraph()
        goal_r = goal_p.add_run("Goal:  ")
        goal_r.bold = True; goal_r.font.size = Pt(10.5); goal_r.font.name = 'Calibri'
        goal_r2 = goal_p.add_run(phase['goal'])
        goal_r2.italic = True; goal_r2.font.size = Pt(10.5); goal_r2.font.name = 'Calibri'
        
        # Deliverables + Milestones in 2 cols
        detail_table = doc.add_table(rows=1, cols=2)
        detail_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        lc = detail_table.rows[0].cells[0]
        rc = detail_table.rows[0].cells[1]
        lc.width = Inches(3.5)
        rc.width = Inches(3.0)
        set_cell_bg(lc, "F9FAFB")
        set_cell_bg(rc, "F0F4FF")
        
        lp = lc.paragraphs[0]
        lp.paragraph_format.space_before = Pt(6)
        lr = lp.add_run("Key Deliverables")
        lr.bold = True; lr.font.size = Pt(10); lr.font.name = 'Calibri'; lr.font.color.rgb = RGBColor(0x7C, 0x3A, 0xED)
        for item in phase['deliverables']:
            ip = lc.add_paragraph()
            ip.paragraph_format.left_indent = Inches(0.15)
            ip.paragraph_format.space_before = Pt(2)
            ip.paragraph_format.space_after = Pt(2)
            ir = ip.add_run(f"✓  {item}")
            ir.font.size = Pt(9.5); ir.font.name = 'Calibri'; ir.font.color.rgb = DARK
        
        rp = rc.paragraphs[0]
        rp.paragraph_format.space_before = Pt(6)
        rr = rp.add_run("Milestones")
        rr.bold = True; rr.font.size = Pt(10); rr.font.name = 'Calibri'; rr.font.color.rgb = PRIMARY
        for ms in phase['milestones']:
            mp = rc.add_paragraph()
            mp.paragraph_format.left_indent = Inches(0.15)
            mp.paragraph_format.space_before = Pt(2)
            mp.paragraph_format.space_after = Pt(2)
            mr = mp.add_run(f"◆  {ms}")
            mr.font.size = Pt(9.5); mr.font.name = 'Calibri'; mr.font.color.rgb = DARK
        
        # Team
        tp = rc.add_paragraph()
        tp.paragraph_format.space_before = Pt(8)
        tr2 = tp.add_run("Team Required")
        tr2.bold = True; tr2.font.size = Pt(10); tr2.font.name = 'Calibri'; tr2.font.color.rgb = SECONDARY
        for tm in phase['team']:
            tm_p = rc.add_paragraph()
            tm_p.paragraph_format.left_indent = Inches(0.15)
            tm_p.paragraph_format.space_before = Pt(1)
            tm_p.paragraph_format.space_after = Pt(1)
            tm_r = tm_p.add_run(f"•  {tm}")
            tm_r.font.size = Pt(9); tm_r.font.name = 'Calibri'; tm_r.font.color.rgb = GRAY
        
        doc.add_paragraph()
    
    # Platform integrations
    add_heading(doc, "4.4  Platform Integrations", level=2)
    
    int_table = doc.add_table(rows=1, cols=4)
    int_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    int_headers = ['Platform', 'Integration Method', 'Data Accessed', 'Phase']
    int_widths = [Inches(1.3), Inches(1.8), Inches(2.5), Inches(1.0)]
    for i, h in enumerate(int_headers):
        cell = int_table.rows[0].cells[i]
        cell.width = int_widths[i]
        set_cell_bg(cell, "7C3AED")
        hp = cell.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_before = Pt(4)
        hp.paragraph_format.space_after = Pt(4)
        hr = hp.add_run(h)
        hr.bold = True; hr.font.size = Pt(9); hr.font.color.rgb = WHITE; hr.font.name = 'Calibri'
    
    for idx, intg in enumerate(d['platform_integrations']):
        row = int_table.add_row()
        bg = "F5F3FF" if idx % 2 == 0 else "FFFFFF"
        values = [intg['platform'], intg['method'], intg['data'], intg['timeline']]
        for ci, val in enumerate(values):
            cell = row.cells[ci]
            cell.width = int_widths[ci]
            set_cell_bg(cell, bg)
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(4)
            cp.paragraph_format.space_after = Pt(4)
            cr = cp.add_run(val)
            cr.font.size = Pt(9.5); cr.font.name = 'Calibri'; cr.font.color.rgb = DARK
    
    doc.add_page_break()


# ─── Module 5: Financial Model ────────────────────────────────────────────────

def build_financial_model(doc):
    d = get_financial_model_data()
    
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = banner.cell(0, 0)
    set_cell_bg(c, hex_to_rgb_str(ACCENT))
    bp = c.paragraphs[0]
    bp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    bp.paragraph_format.space_before = Pt(8)
    bp.paragraph_format.space_after = Pt(8)
    br = bp.add_run("MODULE 5  |  FINANCIAL MODEL / ROI")
    br.bold = True; br.font.size = Pt(13); br.font.color.rgb = WHITE; br.font.name = 'Calibri'
    
    doc.add_paragraph()
    
    # Pricing tiers
    add_heading(doc, "5.1  Pricing Tiers", level=2)
    
    tiers = d['pricing_tiers']
    pt_table = doc.add_table(rows=1, cols=3)
    pt_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, tier in enumerate(tiers):
        cell = pt_table.rows[0].cells[i]
        cell.width = Inches(2.2)
        color_hex = tier['color'].replace('#', '')
        set_cell_bg(cell, color_hex)
        
        p1 = cell.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_before = Pt(8)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(tier['name'])
        r1.bold = True; r1.font.size = Pt(14); r1.font.color.rgb = WHITE; r1.font.name = 'Calibri'
        
        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(2)
        r2 = p2.add_run(f"${tier['price']}/month")
        r2.bold = True; r2.font.size = Pt(22); r2.font.color.rgb = WHITE; r2.font.name = 'Calibri'
        
        for feat in tier['features']:
            fp = cell.add_paragraph()
            fp.paragraph_format.left_indent = Inches(0.15)
            fp.paragraph_format.space_before = Pt(2)
            fp.paragraph_format.space_after = Pt(2)
            fr = fp.add_run(f"✓  {feat}")
            fr.font.size = Pt(8.5); fr.font.name = 'Calibri'; fr.font.color.rgb = RGBColor(0xE0, 0xE7, 0xFF)
        
        tp = cell.add_paragraph()
        tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        tp.paragraph_format.space_before = Pt(6)
        tp.paragraph_format.space_after = Pt(10)
        tr2 = tp.add_run(tier['target'])
        tr2.italic = True; tr2.font.size = Pt(8); tr2.font.name = 'Calibri'; tr2.font.color.rgb = RGBColor(0xC7, 0xD2, 0xFE)
    
    doc.add_paragraph()
    
    # Revenue Projections
    add_heading(doc, "5.2  Revenue Projections (3-Year)", level=2)
    
    rev_table = doc.add_table(rows=1, cols=5)
    rev_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    rev_headers = ['Year', 'Customers', 'Avg MRR/Customer', 'Annual Revenue', 'YoY Growth']
    rev_widths = [Inches(1.0), Inches(1.3), Inches(1.8), Inches(1.8), Inches(1.2)]
    for i, h in enumerate(rev_headers):
        cell = rev_table.rows[0].cells[i]
        cell.width = rev_widths[i]
        set_cell_bg(cell, hex_to_rgb_str(DARK))
        hp = cell.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_before = Pt(4)
        hp.paragraph_format.space_after = Pt(4)
        hr = hp.add_run(h)
        hr.bold = True; hr.font.size = Pt(9); hr.font.color.rgb = WHITE; hr.font.name = 'Calibri'
    
    for idx, proj in enumerate(d['revenue_projections']):
        row = rev_table.add_row()
        bg = "FFF1F2" if idx % 2 == 0 else "FFFFFF"
        values = [
            proj['year'],
            str(proj['customers']),
            f"${proj['avg_mrr']:,}",
            f"${proj['arr']:,}",
            proj['growth']
        ]
        for ci, val in enumerate(values):
            cell = row.cells[ci]
            cell.width = rev_widths[ci]
            set_cell_bg(cell, bg)
            cp = cell.paragraphs[0]
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.space_before = Pt(4)
            cp.paragraph_format.space_after = Pt(4)
            cr = cp.add_run(val)
            cr.font.size = Pt(10); cr.font.name = 'Calibri'
            cr.font.color.rgb = SECONDARY if val.startswith('+') else DARK
            cr.bold = ci == 3
    
    doc.add_paragraph()
    
    # ROI for merchant
    add_heading(doc, "5.3  ROI for a Typical Merchant", level=2)
    
    roi = d['roi_for_merchant']
    
    roi_table = doc.add_table(rows=1, cols=2)
    roi_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    lc = roi_table.rows[0].cells[0]
    rc = roi_table.rows[0].cells[1]
    lc.width = Inches(3.5)
    rc.width = Inches(3.0)
    set_cell_bg(lc, "FFF1F2")
    set_cell_bg(rc, "ECFDF5")
    
    lp = lc.paragraphs[0]
    lp.paragraph_format.space_before = Pt(6)
    lr = lp.add_run("Annual Investment")
    lr.bold = True; lr.font.size = Pt(10); lr.font.name = 'Calibri'; lr.font.color.rgb = ACCENT
    
    ip = lc.add_paragraph()
    ip.paragraph_format.space_before = Pt(2)
    ip.paragraph_format.space_after = Pt(4)
    ir = ip.add_run(roi['investment_label'])
    ir.font.size = Pt(10); ir.font.name = 'Calibri'; ir.font.color.rgb = DARK
    
    lp2 = lc.add_paragraph()
    lp2.paragraph_format.space_before = Pt(6)
    lr2 = lp2.add_run("Benefits (Annual)")
    lr2.bold = True; lr2.font.size = Pt(10); lr2.font.name = 'Calibri'; lr2.font.color.rgb = ACCENT
    
    total = 0
    for benefit in roi['benefits']:
        bp2 = lc.add_paragraph()
        bp2.paragraph_format.left_indent = Inches(0.15)
        bp2.paragraph_format.space_before = Pt(2)
        bp2.paragraph_format.space_after = Pt(2)
        br2 = bp2.add_run(f"{benefit['item']}: ${benefit['annual_value']:,}")
        br2.font.size = Pt(9.5); br2.font.name = 'Calibri'; br2.font.color.rgb = DARK
        total += benefit['annual_value']
    
    rp = rc.paragraphs[0]
    rp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rp.paragraph_format.space_before = Pt(20)
    rr = rp.add_run("Total Annual ROI")
    rr.bold = True; rr.font.size = Pt(11); rr.font.name = 'Calibri'; rr.font.color.rgb = SECONDARY
    
    rp2 = rc.add_paragraph()
    rp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rp2.paragraph_format.space_before = Pt(4)
    rr2 = rp2.add_run(roi['roi_percentage'])
    rr2.bold = True; rr2.font.size = Pt(36); rr2.font.name = 'Calibri'; rr2.font.color.rgb = SECONDARY
    
    rp3 = rc.add_paragraph()
    rp3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rp3.paragraph_format.space_before = Pt(4)
    rr3 = rp3.add_run(f"Total Benefit: ${roi['total_benefit']:,}/year")
    rr3.font.size = Pt(11); rr3.font.name = 'Calibri'; rr3.font.color.rgb = DARK
    
    rp4 = rc.add_paragraph()
    rp4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rp4.paragraph_format.space_before = Pt(8)
    rp4.paragraph_format.space_after = Pt(20)
    rr4 = rp4.add_run(f"Payback Period: < 1 Month")
    rr4.bold = True; rr4.font.size = Pt(10); rr4.font.name = 'Calibri'; rr4.font.color.rgb = SECONDARY
    
    doc.add_paragraph()
    
    # Cost structure
    add_heading(doc, "5.4  Year 1 Cost Structure", level=2)
    
    cost_table = doc.add_table(rows=1, cols=3)
    cost_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cost_headers = ['Category', 'Amount (USD)', 'Notes']
    cost_widths = [Inches(2.5), Inches(1.5), Inches(2.5)]
    for i, h in enumerate(cost_headers):
        cell = cost_table.rows[0].cells[i]
        cell.width = cost_widths[i]
        set_cell_bg(cell, hex_to_rgb_str(DARK))
        hp = cell.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hp.paragraph_format.space_before = Pt(4)
        hp.paragraph_format.space_after = Pt(4)
        hr = hp.add_run(h)
        hr.bold = True; hr.font.size = Pt(9.5); hr.font.color.rgb = WHITE; hr.font.name = 'Calibri'
    
    for idx, cost in enumerate(d['cost_structure']['year1']):
        row = cost_table.add_row()
        is_total = cost.get('is_total', False)
        bg = "1E1B4B" if is_total else ("FFF7ED" if idx % 2 == 0 else "FFFFFF")
        values = [cost['category'], f"${cost['amount']:,}", cost['note']]
        for ci, val in enumerate(values):
            cell = row.cells[ci]
            cell.width = cost_widths[ci]
            set_cell_bg(cell, bg)
            cp = cell.paragraphs[0]
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci == 1 else WD_ALIGN_PARAGRAPH.LEFT
            cp.paragraph_format.space_before = Pt(4)
            cp.paragraph_format.space_after = Pt(4)
            cr = cp.add_run(val)
            cr.font.size = Pt(9.5); cr.font.name = 'Calibri'
            cr.font.color.rgb = WHITE if is_total else DARK
            cr.bold = is_total
    
    doc.add_paragraph()
    
    # Funding
    add_heading(doc, "5.5  Seed Funding Ask", level=2)
    
    fund = d['funding_ask']
    p_fund = doc.add_paragraph()
    r_fund = p_fund.add_run(f"Total Ask: {fund['amount']}  |  Break-even: {d['break_even']['month']}")
    r_fund.bold = True; r_fund.font.size = Pt(13); r_fund.font.name = 'Calibri'; r_fund.font.color.rgb = ACCENT
    
    fund_table = doc.add_table(rows=1, cols=4)
    fund_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    fund_colors = ["4F46E5", "059669", "DC2626", "D97706"]
    for i, use in enumerate(fund['use_of_funds']):
        cell = fund_table.rows[0].cells[i]
        cell.width = Inches(1.6)
        set_cell_bg(cell, fund_colors[i])
        p1 = cell.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_before = Pt(6)
        r1 = p1.add_run(f"{use['pct']}%")
        r1.bold = True; r1.font.size = Pt(20); r1.font.color.rgb = WHITE; r1.font.name = 'Calibri'
        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r2 = p2.add_run(use['category'])
        r2.bold = True; r2.font.size = Pt(8.5); r2.font.color.rgb = WHITE; r2.font.name = 'Calibri'
        p3 = cell.add_paragraph()
        p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p3.paragraph_format.space_after = Pt(8)
        r3 = p3.add_run(f"${use['amount']:,}")
        r3.font.size = Pt(9); r3.font.color.rgb = RGBColor(0xE0, 0xE7, 0xFF); r3.font.name = 'Calibri'


# ─── Closing Page ─────────────────────────────────────────────────────────────

def build_closing(doc, participant_name):
    doc.add_paragraph()
    add_section_divider(doc)
    doc.add_paragraph()
    
    close_table = doc.add_table(rows=1, cols=1)
    close_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = close_table.cell(0, 0)
    set_cell_bg(c, hex_to_rgb_str(DARK))
    
    p1 = c.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(16)
    r1 = p1.add_run("ShopMind AI")
    r1.bold = True; r1.font.size = Pt(22); r1.font.color.rgb = WHITE; r1.font.name = 'Calibri'
    
    p2 = c.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("Automate. Personalize. Grow.")
    r2.italic = True; r2.font.size = Pt(13); r2.font.color.rgb = RGBColor(0x99, 0xF6, 0xE4); r2.font.name = 'Calibri'
    
    p3 = c.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_before = Pt(10)
    r3 = p3.add_run(f"Prepared by: {participant_name}")
    r3.font.size = Pt(11); r3.font.color.rgb = RGBColor(0xE0, 0xE7, 0xFF); r3.font.name = 'Calibri'
    
    p4 = c.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p4.paragraph_format.space_after = Pt(16)
    r4 = p4.add_run("DigiBoost AI-Automator Challenge  |  March 23, 2026  |  DigiBoost LaunchPad 2026")
    r4.font.size = Pt(9); r4.font.color.rgb = GRAY; r4.font.name = 'Calibri'


# ─── Master Generator ─────────────────────────────────────────────────────────

def generate_business_plan(participant_name: str, output_dir: str) -> str:
    doc = Document()
    
    # Page margins
    section = doc.sections[0]
    section.page_width  = Inches(8.5)
    section.page_height = Inches(11)
    section.left_margin   = Inches(1.0)
    section.right_margin  = Inches(1.0)
    section.top_margin    = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    
    # Default font
    doc.styles['Normal'].font.name = 'Calibri'
    doc.styles['Normal'].font.size = Pt(10.5)
    
    build_cover_page(doc, participant_name)
    build_toc(doc)
    build_executive_summary(doc)
    build_ai_solution(doc)
    build_market_analysis(doc)
    build_implementation_plan(doc)
    build_financial_model(doc)
    build_closing(doc, participant_name)
    
    safe_name = "".join(c if c.isalnum() or c in (' ', '_') else '_' for c in participant_name).strip().replace(' ', '_')
    filename = f"{safe_name}_AIChallenge.docx"
    filepath = os.path.join(output_dir, filename)
    doc.save(filepath)
    return filepath
