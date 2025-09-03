# PDF Extractor & Merger

A user-friendly Python application built with PyQt6 for extracting specific pages from PDFs and merging multiple PDFs into a single file.

![Screenshot](screenshot.png)

## Features

- **Drag and Drop**: Easily drag PDF files into the application.
- **Add/Remove PDFs**: Use buttons to add or remove PDFs from the list.
- **Extract Pages**: Select a PDF and specify page numbers (e.g., `1,3-5`) to extract.
- **Merge PDFs**: Merge multiple PDFs in the order listed.
- **Save Files**: Save extracted or merged PDFs to your desired location.
- **Error Handling**: Alerts for invalid pages, missing files, or other common mistakes.

## Installation

1. Ensure [Python](https://www.python.org/) is installed on your system.
2. Install the required packages by running:
   ```bash
   pip install PyQt6 PyPDF2
   ```
3. Run the application using:
   ```bash
   python pdf_tool.py
   ```

## Usage

1. Open the application.
2. Drag and drop PDF files or use the "Add PDF" button.
3. Select a PDF from the list:
   - To extract pages: Click "Extract Pages" and specify page numbers.
   - To merge PDFs: Arrange PDFs in the list as desired and click "Merge PDFs".
4. Save the output file when prompted.

## Notes

- Only PDF files are supported.
- Page numbers start at 1.
- Ensure at least one PDF is selected before extracting or merging.

## License

This project is released under the [MIT License](LICENSE).
