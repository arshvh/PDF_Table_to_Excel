import pdfplumber


def extract_tables(pdf_path):
    """
    Extract tables from a PDF file with customizable
    row and column boundary detection settings.
    """

    extracted_data = []

    print("\n========== TABLE EXTRACTION SETTINGS ==========")
    print("1. Default boundary settings")
    print("2. Customize boundary settings")

    choice = input("\nChoose an option (1 or 2): ").strip()

    table_settings = {}

    if choice == "2":

        print("\nVertical Boundary Strategy")
        print("1. Lines")
        print("2. Text")

        vertical_choice = input("Choose option: ").strip()

        vertical_strategy = {
            "1": "lines",
            "2": "text"
        }.get(vertical_choice, "lines")

        print("\nHorizontal Boundary Strategy")
        print("1. Lines")
        print("2. Text")

        horizontal_choice = input("Choose option: ").strip()

        horizontal_strategy = {
            "1": "lines",
            "2": "text"
        }.get(horizontal_choice, "lines")

        try:
            snap_tolerance = int(
                input("Enter snap tolerance (default 3): ") or 3
            )

            join_tolerance = int(
                input("Enter join tolerance (default 3): ") or 3
            )

            intersection_tolerance = int(
                input("Enter intersection tolerance (default 3): ") or 3
            )

            if min(
                snap_tolerance,
                join_tolerance,
                intersection_tolerance
            ) < 0:
                raise ValueError("Tolerance cannot be negative.")

        except ValueError:
            print("Invalid tolerance. Using default settings.")

            snap_tolerance = 3
            join_tolerance = 3
            intersection_tolerance = 3

        table_settings = {
            "vertical_strategy": vertical_strategy,
            "horizontal_strategy": horizontal_strategy,
            "snap_tolerance": snap_tolerance,
            "join_tolerance": join_tolerance,
            "intersection_tolerance": intersection_tolerance
        }

    else:
        print("Using default extraction settings.")

    try:

        with pdfplumber.open(pdf_path) as pdf:

            for page_number, page in enumerate(pdf.pages, start=1):

                try:

                    if table_settings:
                        tables = page.extract_tables(
                            table_settings=table_settings
                        )
                    else:
                        tables = page.extract_tables()

                    if tables:

                        for table_number, table in enumerate(
                            tables, start=1
                        ):

                            extracted_data.append({
                                "page": page_number,
                                "table_number": table_number,
                                "data": table
                            })

                        print(
                            f"Page {page_number}: "
                            f"{len(tables)} table(s) extracted."
                        )

                    else:
                        print(
                            f"No table found on page {page_number}."
                        )

                except Exception as error:
                    print(
                        f"Error extracting page {page_number}: {error}"
                    )

        return extracted_data

    except Exception as error:

        print(f"Error reading PDF: {error}")
        return []