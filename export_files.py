from docx import Document
from docx.shared import Inches
from pptx import Presentation
from pptx.util import Pt
from pptx.util import Inches as PptInches
from io import BytesIO
import textwrap


def export_word(content, image=None):

    doc = Document()

    doc.add_heading(
        "Class Activity Designer using GenAI", 0
    )

    for line in content.splitlines():

        if line.startswith("#"):
            doc.add_heading(
                line.lstrip("# "), level=1
            )

        elif line.strip():
            doc.add_paragraph(
                line.replace("**", "")
            )

    if image:
        doc.add_heading("Educational Diagram", level=1)

        doc.add_picture(
            BytesIO(image),
            width=Inches(6)
        )

    file = BytesIO()
    doc.save(file)
    file.seek(0)

    return file


def export_ppt(content, image=None):

    prs = Presentation()

    slide = prs.slides.add_slide(
        prs.slide_layouts[0]
    )

    slide.shapes.title.text = "Class Activity Designer"

    slide.placeholders[1].text = (
        "Generated Classroom Activity using GenAI"
    )

    lines = textwrap.wrap(
        content.replace("**", "").replace("#", ""),
        width=75
    )

    for i in range(0, len(lines), 12):

        slide = prs.slides.add_slide(
            prs.slide_layouts[1]
        )

        slide.shapes.title.text = "Classroom Activity"

        body = slide.placeholders[1].text_frame

        body.text = "\n".join(lines[i:i+12])

        for paragraph in body.paragraphs:
            paragraph.font.size = Pt(18)

    if image:

        slide = prs.slides.add_slide(
            prs.slide_layouts[5]
        )

        slide.shapes.title.text = "Educational Diagram"

        slide.shapes.add_picture(
            BytesIO(image),
            PptInches(1.5),
            PptInches(1.5),
            height=PptInches(5)
        )

    file = BytesIO()
    prs.save(file)
    file.seek(0)

    return file