PDF Table to Excel Converter
A Python-based web application that extracts tables from PDF documents and converts them into professionally formatted Excel workbooks.

Features
PDF document upload.
Automatic PDF table detection.
Select specific PDF pages.
Extract multiple tables.
Preview extracted tables.
Select individual tables for export.
Export tables into separate Excel worksheets.
Automatic column width adjustment.
Text wrapping and cell formatting.
Extraction error reporting.
Responsive web interface.
Technology Stack
Python 3
Flask
HTML5
CSS3
JavaScript
pdfplumber
Pandas
OpenPyXL
Installation
Clone the repository.

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Open your browser:

http://127.0.0.1:5000

Project Structure
PDF_to_Excel_Converter/

app.py
config.py
requirements.txt
src/
templates/
static/
uploads/
output/
sample_pdfs/
Output
Extracted PDF tables are exported into Excel workbooks (.xlsx).

Each extracted table is placed in a separate worksheet.

Limitations
Scanned PDFs may require OCR processing. Complex layouts and merged cells may require manual verification.

Developer
Mohammad Arshil Harun Vhora

Python Internship Project – DIGOL TECH
