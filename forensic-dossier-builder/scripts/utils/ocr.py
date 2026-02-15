import logging
import os

logger = logging.getLogger(__name__)

try:
    import pytesseract
    from PIL import Image
    HAS_PYTESSERACT = True
except ImportError:
    HAS_PYTESSERACT = False
    logger.warning("pytesseract not found. OCR capabilities will be limited.")

try:
    import fitz  # PyMuPDF
    HAS_PYMUPDF = True
except ImportError:
    HAS_PYMUPDF = False
    logger.warning("PyMuPDF (fitz) not found. PDF text extraction will be limited.")


def extract_text(file_path):
    """
    Extracts text from a file (PDF or Image) using available tools.
    Returns a string of extracted text.
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif ext in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
        return extract_text_from_image(file_path)
    elif ext in ['.txt', '.md', '.csv']:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading text file {file_path}: {e}")
            return ""
    else:
        logger.warning(f"Unsupported file type for text extraction: {ext}")
        return ""

def extract_text_from_pdf(file_path):
    text = ""
    if HAS_PYMUPDF:
        try:
            doc = fitz.open(file_path)
            for page in doc:
                text += page.get_text()
            return text
        except Exception as e:
            logger.error(f"Error extracting text from PDF {file_path} with PyMuPDF: {e}")

    # Fallback or if PyMuPDF failed/missing (could try pypdf or similar if added)
    if not text and HAS_PYTESSERACT:
        # Placeholder for PDF to Image -> OCR if needed, but keeping it simple for now
        logger.info(f"PyMuPDF failed or missing. Skipping complex OCR for PDF: {file_path}")

    return text

def extract_text_from_image(file_path):
    if HAS_PYTESSERACT:
        try:
            return pytesseract.image_to_string(Image.open(file_path))
        except Exception as e:
            logger.error(f"Error extracting text from image {file_path}: {e}")
            return ""
    else:
        logger.warning(f"OCR not available for image: {file_path}")
        return ""
