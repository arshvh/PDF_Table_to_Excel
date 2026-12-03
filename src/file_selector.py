from tkinter import Tk, filedialog


def select_pdf_file():
    """
    Open a dialog box to select a PDF file.
    """

    root = Tk()
    root.withdraw()

    root.attributes("-topmost", True)

    pdf_path = filedialog.askopenfilename(
        title="Select a PDF File",
        filetypes=[
            ("PDF Files", "*.pdf"),
            ("All Files", "*.*")
        ]
    )

    root.destroy()

    if pdf_path:
        print(f"Selected PDF: {pdf_path}")
        return pdf_path

    print("No PDF file selected.")
    return None