import pdfplumber


def generate_page_report(pdf_path):
    """
    Generate a report showing table detection status
    for every PDF page.
    """

    page_report = []

    try:
        with pdfplumber.open(pdf_path) as pdf:

            for page_number, page in enumerate(pdf.pages, start=1):

                try:
                    tables = page.extract_tables()
                    text = page.extract_text()

                    if tables:
                        status = "Table Detected"

                    elif not text or not text.strip():
                        status = "Possibly Scanned Page"

                    else:
                        status = "No Table Detected"

                except Exception as error:
                    status = f"Extraction Error: {error}"

                page_report.append({
                    "page": page_number,
                    "status": status
                })

    except Exception as error:
        print(f"Unable to read PDF: {error}")
        return []

    print("\n========== PDF PAGE REPORT ==========\n")

    for report in page_report:
        print(f"Page {report['page']}: {report['status']}")

    print("\n=====================================\n")

    return page_report