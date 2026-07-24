from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


class PDFReader:

    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def extract_text(self):
        return extract_text_from_pdf(self.pdf_path)