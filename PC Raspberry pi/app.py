from flask import Flask, abort, render_template, request, send_file, url_for
import os

import mammoth

app = Flask(__name__, static_url_path='/static')

# *** Ruta REAL de tu USB ***
# Permite configurar la ruta a través de la variable de entorno ROOT_PATH.
# Si no existe, se crea de manera segura para evitar errores de arranque.
ROOT_PATH = os.environ.get("ROOT_PATH", os.path.expanduser("~/drive_root"))
os.makedirs(ROOT_PATH, exist_ok=True)

# ===============================
#   LISTAR ARCHIVOS / CARPETAS
# ===============================
@app.route("/ver/<path:subpath>")
@app.route("/ver/", defaults={"subpath": ""})
def ver(subpath):
    # construir ruta segura dentro de `ROOT_PATH`
    ruta = safe_path(subpath)

    if not os.path.exists(ruta):
        return "Carpeta no encontrada"

    if os.path.isfile(ruta):
        return visor_archivo(subpath)

    # Listar contenido
    items = []
    for elemento in os.listdir(ruta):
        full = os.path.join(ruta, elemento)
        es_carpeta = os.path.isdir(full)

        # Detectar icono según extensión
        ext = elemento.lower().split(".")[-1]
        icono = "/static/icons/"

        if es_carpeta:
            icono += "folder.png"
        elif ext in ["png", "jpg", "jpeg", "gif"]:
            icono += "img.png"
        elif ext in ["mp4", "mov", "avi"]:
            icono += "video.png"
        elif ext == "pdf":
            icono += "pdf.png"
        elif ext in ["doc", "docx"]:
            icono += "word.png"
        elif ext in ["xls", "xlsx"]:
            icono += "excel.png"
        elif ext in ["ppt", "pptx"]:
            icono += "ppt.png"
        elif ext == "txt":
            icono += "txt.png"
        elif ext == "zip":
            icono += "zip.png"
        else:
            icono += "file.png"

        items.append({
            "nombre": elemento,
            "url": os.path.join(subpath, elemento).replace("\\", "/"),
            "es_carpeta": es_carpeta,
            "icono": icono
        })

    return render_template("index.html", items=items)


# ===============================
#   VISOR DE ARCHIVOS
# ===============================
@app.route("/visor/<path:subpath>")
def visor_archivo(subpath):
    # obtener ruta física y extensión
    ruta = safe_path(subpath)
    if not os.path.exists(ruta):
        abort(404)
    ext = subpath.split(".")[-1].lower()

    if ext in ["png", "jpg", "jpeg", "gif"]:
        return render_template("visor_img.html", archivo=subpath)

    if ext in ["mp4", "mov", "avi"]:
        return render_template("visor_video.html", archivo=subpath)

    if ext == "pdf":
        return render_template("visor_pdf.html", archivo=subpath)

    if ext == "txt":
        contenido = read_text_file(ruta)
        return render_template("visor_txt.html", archivo=subpath, content=contenido)

    if ext in ["doc", "docx"]:
        # soportar .docx mediante mammoth (si falla, informar)
        if ext == "docx":
            try:
                with open(ruta, "rb") as docx_file:
                    html = mammoth.convert_to_html(docx_file).value
                return render_template("visor_docx.html", contenido=html, nombre=os.path.basename(ruta))
            except Exception as e:
                return f"Error al convertir .docx: {e}", 500
        # .doc (binario) no soportado directamente
        return "Formato .doc no soportado", 415

    if ext in ["xls", "xlsx"]:
        archivo_url = url_for("archivo", subpath=subpath, _external=True)
        return render_template("visor_excel.html", archivo=subpath, archivo_url=archivo_url)

    if ext in ["ppt", "pptx"]:
        archivo_url = url_for("archivo", subpath=subpath, _external=True)
        return render_template("visor_ppt.html", archivo=subpath, archivo_url=archivo_url)

    abort(415)


# ===============================
#   DESCARGA DIRECTA DEL ARCHIVO
# ===============================
@app.route("/archivo/<path:subpath>")
def archivo(subpath):
    ruta = safe_path(subpath)
    if not os.path.exists(ruta):
        abort(404)
    download = request.args.get("download")
    return send_file(ruta, as_attachment=download == "1")


# ---------------------
# Utilidades
# ---------------------
def safe_path(subpath: str) -> str:
    """Construye una ruta normalizada dentro de ROOT_PATH y evita path traversal.

    Si la ruta resultante no está dentro de ROOT_PATH se devuelve 403.
    """
    # normalizar separadores
    root_norm = os.path.normpath(ROOT_PATH).replace("\\", "/")
    ruta = os.path.normpath(os.path.join(ROOT_PATH, subpath)).replace("\\", "/")
    # asegurar que la ruta empieza por el root normalizado
    if not ruta.lower().startswith(root_norm.lower()):
        abort(403)
    return ruta


def read_text_file(path: str, encoding: str = "utf-8") -> str:
    """Return the text content of a file, handling decoding issues gracefully."""

    try:
        with open(path, "r", encoding=encoding, errors="replace") as f:
            return f.read()
    except OSError:
        abort(404)


if __name__ == "__main__":
    app.run(debug=True)
