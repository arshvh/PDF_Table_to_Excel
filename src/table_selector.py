def select_tables(tables):
    """
    Allow users to select specific extracted tables.
    """

    if not tables:
        print("No tables available.")
        return []

    print("\n========== AVAILABLE TABLES ==========")

    for index, table in enumerate(tables, start=1):
        print(
            f"{index}. Page {table['page']} "
            f"- Table {table['table_number']}"
        )

    print("\n1. Export all tables")
    print("2. Select specific tables")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        return tables

    elif choice == "2":

        selection = input(
            "Enter table numbers separated by commas (e.g. 1,3): "
        )

        try:
            indexes = [
                int(number.strip())
                for number in selection.split(",")
            ]

            if not indexes or any(
                number < 1 or number > len(tables)
                for number in indexes
            ):
                print("Invalid table selection.")
                return []

            return [
                tables[index - 1]
                for index in sorted(set(indexes))
            ]

        except ValueError:
            print("Please enter valid table numbers.")
            return []

    else:
        print("Invalid choice.")
        return []