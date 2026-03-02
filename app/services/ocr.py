from PIL import Image
import pytesseract

# Configurar la ruta del ejecutable de Tesseract si es necesario
pytesseract.pytesseract.tesseract_cmd = (
    r'C:\Program Files\Tesseract-OCR\tesseract.exe'
)


def realizar_ocr(imagen_path, lenguaje='eng'):
    """Realiza OCR en la imagen especificada y devuelve el texto extraído."""
    texto = pytesseract.image_to_string(Image.open(imagen_path), lang=lenguaje)
    return texto
