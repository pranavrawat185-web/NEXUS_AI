from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
def save_txt(paper, filename):

    with open(filename, "w", encoding="utf-8") as file:
        file.write(paper)

    print(f"\nPaper saved as {filename}")

def save_pdf(paper, filename):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    for line in paper.split("\n"):
        story.append(Paragraph(line, styles["BodyText"]))

    doc.build(story)

    print(f"\nPaper saved as {filename}")