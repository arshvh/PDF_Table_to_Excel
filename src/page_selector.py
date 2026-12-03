def select_pages(total_pages):
    """
    Allow users to select specific PDF pages.
    """

    print(f"\nTotal pages in PDF: {total_pages}")

    print("\n1. Extract all pages")
    print("2. Select specific pages")

    choice = input("\nEnter your choice (1 or 2): ")

    if choice == "1":
        return list(range(1, total_pages + 1))

    elif choice == "2":

        user_input = input(
            "Enter page numbers separated by commas (e.g. 1,3,5): "
        )

        try:
            selected_pages = [
                int(page.strip())
                for page in user_input.split(",")
            ]

            if not selected_pages:
                print("No pages selected.")
                return []

            if any(page < 1 or page > total_pages for page in selected_pages):
                print("Invalid page number.")
                return []

            return sorted(set(selected_pages))

        except ValueError:
            print("Please enter valid page numbers.")
            return []

    else:
        print("Invalid choice.")
        return []