
from pathlib import Path
import fitz

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def load_pdfs():
    pdf_files = sorted(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDFs found. Add your six PDFs to the data folder."
        )

    all_pages = []

    for pdf_path in pdf_files:
        with fitz.open(pdf_path) as pdf:
            for page_number, page in enumerate(pdf, start=1):
                text = page.get_text("text").strip()

                if text:
                    all_pages.append({
                        "source": pdf_path.name,
                        "page": page_number,
                        "text": text
                    })

    return all_pages


if __name__ == "__main__":
    pages = load_pdfs()

    print("PDF loading successful!")
    print("Total pages extracted:", len(pages))

    for page in pages:
        print(page["source"], "Page:", page["page"])
