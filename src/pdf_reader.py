from pypdf import PdfReader


def extract_pdf_text(pdf_file):
    """
    Extract text from uploaded resume PDF
    """

    reader = PdfReader(pdf_file)

    resume_text = ""

    for page in reader.pages:

        text = page.extract_text()

        if text:

            resume_text += text + "\n"

    return resume_text
