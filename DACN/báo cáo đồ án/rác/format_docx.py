import docx
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document('BaoCaoDoAn_Nhom14_NewOutline.docx')

# Set page margins
for section in doc.sections:
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)

# Modify all styles to use Times New Roman, black
for style in doc.styles:
    if hasattr(style, 'font'):
        style.font.name = 'Times New Roman'
        style.font.color.rgb = RGBColor(0, 0, 0)

# Specifically format Normal style
normal_style = doc.styles['Normal']
normal_style.font.name = 'Times New Roman'
normal_style.font.size = Pt(13)
normal_style.font.color.rgb = RGBColor(0, 0, 0)
normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
normal_style.paragraph_format.line_spacing = 1.5

# Ensure headings are formatted correctly (usually larger)
for i in range(1, 4):
    style_name = f'Heading {i}'
    try:
        heading = doc.styles[style_name]
        heading.font.name = 'Times New Roman'
        heading.font.color.rgb = RGBColor(0, 0, 0)
        heading.font.bold = True
        heading.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        heading.paragraph_format.line_spacing = 1.5
        if i == 1:
            heading.font.size = Pt(16)
        elif i == 2:
            heading.font.size = Pt(14)
        elif i == 3:
            heading.font.size = Pt(13)
    except KeyError:
        pass

# Iterate over all paragraphs to enforce formatting just in case
for para in doc.paragraphs:
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for run in para.runs:
        run.font.name = 'Times New Roman'
        run.font.color.rgb = RGBColor(0, 0, 0)

# Iterate over all tables to apply borders and formatting
for table in doc.tables:
    table.style = 'Table Grid' # Standard borders
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for run in para.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(13)
                    run.font.color.rgb = RGBColor(0, 0, 0)

doc.save('BaoCaoDoAn_Nhom14_NewOutline_Chuan.docx')
print('Done format!')
