import pandas as pd
from pathlib import Path


def export_tables(tables, output_path):
    """
    Export extracted PDF tables into an Excel workbook.
    Each table will be saved in a separate worksheet.
    """

    output_path = Path(output_path)

    try:
        if not tables:
            print("No tables available for export.")
            return False

        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:

            for index, table_info in enumerate(tables, start=1):

                page_number = table_info["page"]
                table_number = table_info["table_number"]
                table_data = table_info["data"]

                dataframe = pd.DataFrame(table_data)

                sheet_name = f"Page{page_number}_Table{table_number}"

                dataframe.to_excel(
                    writer,
                    sheet_name=sheet_name[:31],
                    index=False,
                    header=False
                )

        print(f"Excel file successfully created: {output_path}")
        return True

    except Exception as error:
        print(f"Excel export error: {error}")
        return False