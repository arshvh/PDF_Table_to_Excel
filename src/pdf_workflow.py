import pdfplumber
from pathlib import Path

from src.pdf_extractor import extract_tables
from src.page_selector import select_pages
from src.table_preview import preview_tables
from src.excel_exporter import export_tables
from src.table_selector import select_tables
from src.page_report import generate_page_report


def process_pdf(pdf_path):

    # Step 1: Count PDF pages
    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)

    print(f"\nPDF contains {total_pages} pages.")

    # Step 2: Generate page report
    print("\nGenerating PDF page report...")
    generate_page_report(pdf_path)

    # Step 3: Select pages
    selected_pages = select_pages(total_pages)

    if not selected_pages:
        print("No valid pages selected.")
        return

    # Step 4: Extract tables
    print("\nExtracting tables...")

    all_tables = extract_tables(pdf_path)

    # Step 5: Filter selected pages
    selected_tables = [
        table for table in all_tables
        if table["page"] in selected_pages
    ]

    if not selected_tables:
        print("No tables found on selected pages.")
        return

    # Step 6: Preview extracted tables
    print("\nPreviewing extracted tables...")
    preview_tables(selected_tables)

    # Step 7: Select tables for export
    print("\nSelect tables for Excel export.")

    tables_to_export = select_tables(selected_tables)

    if not tables_to_export:
        print("No tables selected for export.")
        return

    # Step 8: Export selected tables
    output_path = Path("output") / "extracted_tables.xlsx"

    output_path.parent.mkdir(parents=True, exist_ok=True)

    success = export_tables(tables_to_export, output_path)

    if success:
        print("\n===================================")
        print("       EXPORT COMPLETED!")
        print("===================================")
        print(f"Excel file saved at: {output_path.resolve()}")
    else:
        print("Excel export failed.")