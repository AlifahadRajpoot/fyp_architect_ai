from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib.pagesizes import letter

def generate_pdf(
    file_path: str,
    title: str,
    sections: list
):

    """
    Generate PDF document
    from structured sections.
    """

    document = SimpleDocTemplate(
        file_path,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    elements = []

    title_paragraph = Paragraph(
        title,
        styles["Title"]
    )

    elements.append(
        title_paragraph
    )

    elements.append(
        Spacer(1, 12)
    )

    for section in sections:

        heading = Paragraph(
            section["heading"],
            styles["Heading2"]
        )

        content = Paragraph(
            section["content"],
            styles["BodyText"]
        )

        elements.append(
            heading
        )

        elements.append(
            Spacer(1, 8)
        )

        elements.append(
            content
        )

        elements.append(
            Spacer(1, 16)
        )

    document.build(
        elements
    )

    return file_path