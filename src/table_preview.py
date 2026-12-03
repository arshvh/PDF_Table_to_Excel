import pandas as pd


def preview_tables(tables):
    """
    Display extracted PDF tables for user review.
    """

    if not tables:
        print("No tables available for preview.")
        return

    print("\n========== EXTRACTED TABLES ==========\n")

    for index, table_info in enumerate(tables, start=1):

        page_number = table_info["page"]
        table_number = table_info["table_number"]
        table_data = table_info["data"]

        dataframe = pd.DataFrame(table_data)

        print(f"\nTable {index}")
        print(f"Source Page: {page_number}")
        print(f"Table Number: {table_number}")
        print("--------------------------------------")

        print(dataframe.to_string(index=False, header=False))

        print("--------------------------------------")

    print("\n========== PREVIEW COMPLETED ==========\n")