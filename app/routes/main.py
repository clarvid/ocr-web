from flask import (
    Blueprint, render_template, request, flash, redirect, get_flashed_messages, url_for
    )
from app.services.ocr import realizar_ocr


#  Se creal el blueprint para las rutas principales
main = Blueprint('main', __name__)


# Ruta de ejemplo para verificar que el servicio está funcionando
@main.route('/')
def home():
    mensajes = get_flashed_messages()
    texto = mensajes[0] if mensajes else ""
    return render_template("index.html", texto=texto)


# Ruta para verificar el estado del servicio
@main.route('/status')
def status():
    return {
        "status": "ok",
        "message": "El servicio está funcionando correctamente."
    }


# Ruta para manejar la subida de imágenes y realizar OCR
@main.route('/ocr', methods=['POST'])
def ocr():
    if 'imagen' not in request.files:
        return redirect(url_for('main.home'))

    imagen = request.files['imagen']
    lenguaje = request.form.get('idioma', 'eng')
    texto = realizar_ocr(imagen, lenguaje)

    flash(texto)
    return redirect(url_for('main.home'))
    # return render_template("index.html", texto=texto)
