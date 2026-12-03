from src.file_selector import select_pdf_file
from src.pdf_workflow import process_pdf


def main():

    print("=" * 45)
    print("       PDF TABLE TO EXCEL CONVERTER")
    print("=" * 45)

    # Step 1: Select PDF
    pdf_path = select_pdf_file()

    if not pdf_path:
        print("No PDF selected. Exiting application.")
        return

    # Step 2: Process PDF
    try:
        process_pdf(pdf_path)

        print("\nProject execution completed!")

    except Exception as error:
        print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()