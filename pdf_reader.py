from pypdf import PdfReader


def read_pdf(pdf):

    reader = PdfReader(pdf)

    text = ""

    for page in reader.pages:
        txt = page.extract_text()

        if txt:
            text += txt

    return text