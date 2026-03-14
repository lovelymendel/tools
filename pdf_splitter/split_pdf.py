# example command line:
# $python split_pdf.py input.pdf output_folder 25

import os
import argparse
from pypdf import PdfReader, PdfWriter   # pip install pypdf

def split_pdf(input_pdf, output_folder, pages_per_file):
    os.makedirs(output_folder, exist_ok=True)

    reader = PdfReader(input_pdf)
    total_pages = len(reader.pages)

    file_count = 1

    for start in range(0, total_pages, pages_per_file):
        writer = PdfWriter()

        for page in range(start, min(start + pages_per_file, total_pages)):
            writer.add_page(reader.pages[page])

        output_path = os.path.join(output_folder, f"output_{file_count}.pdf")

        with open(output_path, "wb") as f:
            writer.write(f)

        file_count += 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Split PDF into multiple files.")
    
    parser.add_argument("input_pdf", help="Path to input PDF")
    parser.add_argument("output_folder", help="Folder to store output PDFs")
    parser.add_argument("pages_per_file", type=int, help="Pages per output PDF")

    args = parser.parse_args()

    split_pdf(args.input_pdf, args.output_folder, args.pages_per_file)