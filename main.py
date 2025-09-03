import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton,
    QFileDialog, QListWidget, QLineEdit, QHBoxLayout, QMessageBox, QInputDialog
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QDragEnterEvent, QDropEvent
from PyPDF2 import PdfReader, PdfWriter


class PDFTool(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF Extractor & Merger")
        self.setGeometry(100, 100, 700, 500)
        self.setAcceptDrops(True)

        self.pdf_files = []  # List of PDF file paths

        # Main layout
        layout = QVBoxLayout()

        # Instructions label
        self.label = QLabel("Drag and drop PDF files here or use 'Add PDF' button.")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

        # PDF list widget
        self.pdf_list = QListWidget()
        layout.addWidget(self.pdf_list)

        # Buttons layout
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add PDF")
        self.add_btn.clicked.connect(self.add_pdf)
        btn_layout.addWidget(self.add_btn)

        self.remove_btn = QPushButton("Remove Selected")
        self.remove_btn.clicked.connect(self.remove_selected)
        btn_layout.addWidget(self.remove_btn)

        self.extract_btn = QPushButton("Extract Pages")
        self.extract_btn.clicked.connect(self.extract_pages)
        btn_layout.addWidget(self.extract_btn)

        self.merge_btn = QPushButton("Merge PDFs")
        self.merge_btn.clicked.connect(self.merge_pdfs)
        btn_layout.addWidget(self.merge_btn)

        self.save_btn = QPushButton("Save File")
        self.save_btn.clicked.connect(self.save_file)
        btn_layout.addWidget(self.save_btn)

        layout.addLayout(btn_layout)

        # Status label
        self.status_label = QLabel("")
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    # Enable drag-and-drop
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent):
        for url in event.mimeData().urls():
            file_path = url.toLocalFile()
            if file_path.lower().endswith(".pdf"):
                if file_path not in self.pdf_files:
                    self.pdf_files.append(file_path)
                    self.pdf_list.addItem(file_path)
        self.status_label.setText(f"{len(self.pdf_files)} PDF(s) loaded.")

    # Add PDF via file dialog
    def add_pdf(self):
        files, _ = QFileDialog.getOpenFileNames(self, "Select PDF Files", "", "PDF Files (*.pdf)")
        for file_path in files:
            if file_path not in self.pdf_files:
                self.pdf_files.append(file_path)
                self.pdf_list.addItem(file_path)
        self.status_label.setText(f"{len(self.pdf_files)} PDF(s) loaded.")

    # Remove selected PDFs from the list
    def remove_selected(self):
        selected_items = self.pdf_list.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Warning", "No PDF selected to remove.")
            return
        for item in selected_items:
            self.pdf_files.remove(item.text())
            self.pdf_list.takeItem(self.pdf_list.row(item))
        self.status_label.setText(f"{len(self.pdf_files)} PDF(s) loaded.")

    # Extract specific pages from a selected PDF
    def extract_pages(self):
        if len(self.pdf_files) == 0:
            QMessageBox.warning(self, "Warning", "No PDF loaded.")
            return
        selected_items = self.pdf_list.selectedItems()
        if len(selected_items) != 1:
            QMessageBox.warning(self, "Warning", "Please select exactly one PDF to extract pages from.")
            return
        pdf_path = selected_items[0].text()
        reader = PdfReader(pdf_path)
        total_pages = len(reader.pages)

        pages_str, ok = QInputDialog.getText(
            self, "Extract Pages",
            f"Enter page numbers to extract (e.g., 1,3-5) from '{pdf_path}' (Total pages: {total_pages}):"
        )
        if not ok or not pages_str.strip():
            return

        # Parse page numbers
        try:
            pages_to_extract = self.parse_pages(pages_str, total_pages)
        except ValueError as e:
            QMessageBox.critical(self, "Error", str(e))
            return

        writer = PdfWriter()
        for page_num in pages_to_extract:
            writer.add_page(reader.pages[page_num - 1])

        save_path, _ = QFileDialog.getSaveFileName(self, "Save Extracted PDF", "", "PDF Files (*.pdf)")
        if save_path:
            if not save_path.lower().endswith(".pdf"):
                save_path += ".pdf"
            with open(save_path, "wb") as f:
                writer.write(f)
            QMessageBox.information(self, "Success", f"Extracted pages saved to {save_path}")

    # Merge PDFs in the order of the list
    def merge_pdfs(self):
        if len(self.pdf_files) < 2:
            QMessageBox.warning(self, "Warning", "Load at least 2 PDFs to merge.")
            return

        save_path, _ = QFileDialog.getSaveFileName(self, "Save Merged PDF", "", "PDF Files (*.pdf)")
        if not save_path:
            return
        if not save_path.lower().endswith(".pdf"):
            save_path += ".pdf"

        writer = PdfWriter()
        try:
            for pdf_path in self.pdf_files:
                reader = PdfReader(pdf_path)
                for page in reader.pages:
                    writer.add_page(page)
            with open(save_path, "wb") as f:
                writer.write(f)
            QMessageBox.information(self, "Success", f"Merged PDF saved to {save_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to merge PDFs: {str(e)}")

    # Placeholder for save file (used in merging or extraction)
    def save_file(self):
        QMessageBox.information(self, "Info", "Use 'Extract Pages' or 'Merge PDFs' to save files.")

    # Helper to parse page ranges like "1,3-5"
    def parse_pages(self, pages_str, total_pages):
        pages = set()
        for part in pages_str.split(','):
            part = part.strip()
            if '-' in part:
                start, end = map(int, part.split('-'))
                if start < 1 or end > total_pages or start > end:
                    raise ValueError(f"Invalid page range: {part}")
                pages.update(range(start, end + 1))
            else:
                num = int(part)
                if num < 1 or num > total_pages:
                    raise ValueError(f"Invalid page number: {num}")
                pages.add(num)
        return sorted(pages)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PDFTool()
    window.show()
    sys.exit(app.exec())
