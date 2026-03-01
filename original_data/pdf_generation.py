# This file is used to generate PDF files from the reading materials.
# Reading material is stored in csv file, presented with two columns: "title" and "content".
# The generated PDF file will contain the title and content of each reading material.

import os
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
import re




csv_file = r'D:\project\retrieve_Augement_Generation_for_TOEFL_Reading\Reading_material\TOEFL_Reading_content.csv'
csv_file_2 = r'D:\project\retrieve_Augement_Generation_for_TOEFL_Reading\Reading_material\TOEFL_Reading_content (1).csv'

df_1 = pd.read_csv(csv_file)
df_2 = pd.read_csv(csv_file_2)

df = pd.concat([df_1, df_2], ignore_index=True)

output_dir = "pdf_output"
os.makedirs(output_dir, exist_ok=True)

# ========= 3. 遍历生成PDF =========
for index, row in df.iterrows():

    title = str(row["Title"])
    content = str(row["Content"])

    # 去除非法文件名字符
    safe_title = re.sub(r'[\\/*?:"<>|]', "", title)
    file_path = os.path.join(output_dir, f"{safe_title}.pdf")

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    elements = []

    styles = getSampleStyleSheet()

    # ===== 标题样式 =====
    title_style = ParagraphStyle(
        name="TitleStyle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=18,
        spaceAfter=15,
    )

    # ===== 正文样式 =====
    content_style = ParagraphStyle(
        name="ContentStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=12,
        leading=18,
    )

    # 添加标题
    elements.append(Paragraph(title, title_style))
    elements.append(Spacer(1, 0.3 * inch))

    # 处理多段落
    paragraphs = content.split("\n")
    for para in paragraphs:
        elements.append(Paragraph(para, content_style))
        elements.append(Spacer(1, 0.2 * inch))

    doc.build(elements)
    print(f"Generated PDF: {title}")

print("✅ All PDFs generated successfully.")