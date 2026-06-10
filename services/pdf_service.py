import os
import fitz  # PyMuPDF
import re

class PDFService:
    @staticmethod
    def extract_text(file_path):
        """Extracts text from a PDF file."""
        doc = fitz.open(file_path)
        pages_content = []
        full_text = ""
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text = page.get_text()
            pages_content.append({"page": page_num + 1, "text": text})
            full_text += text + "\n"
            
        doc.close()
        return full_text, pages_content

    @staticmethod
    def chunk_text(text, chunk_size=3500):
        """Splits text into chunks of approximately chunk_size words."""
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks
