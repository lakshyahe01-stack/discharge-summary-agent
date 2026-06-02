import fitz
import pytesseract
from PIL import Image


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def read_pdf(path):

    doc = fitz.open(path)

    extracted = []

    for i in range(len(doc)):

        page = doc.load_page(i)

        text = page.get_text()

        if text.strip():

            extracted.append(text)

        else:

            pix = page.get_pixmap(dpi=300)

            img = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            ocr = pytesseract.image_to_string(img)

            extracted.append(ocr)

            print(f"OCR page {i+1}")

    final = "\n".join(extracted)

    print("\nTEXT LENGTH:", len(final))

    print("\nPREVIEW:\n")
    print(final[:3000])

    return final