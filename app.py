from io import BytesIO
from flask import Flask, render_template, request, send_file
from pypdf import PdfReader, PdfWriter
from PIL import Image

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024


def fail(message):
    return render_template("index.html", error=message), 400


def send_pdf(writer, name):
    out = BytesIO()
    writer.write(out)
    out.seek(0)
    return send_file(out, as_attachment=True, download_name=name, mimetype="application/pdf")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/merge", methods=["POST"])
def merge():
    files = [f for f in request.files.getlist("pdfs") if f.filename]
    if len(files) < 2:
        return fail("Choose at least 2 PDF files.")
    writer = PdfWriter()
    try:
        for f in files:
            writer.append(PdfReader(BytesIO(f.read())))
    except Exception:
        return fail("One of the files is not a valid PDF.")
    return send_pdf(writer, "merged.pdf")


@app.route("/split", methods=["POST"])
def split():
    f = request.files.get("pdf")
    pages = request.form.get("pages", "").strip()
    if not f or not f.filename:
        return fail("Choose a PDF file.")
    try:
        reader = PdfReader(BytesIO(f.read()))
        total = len(reader.pages)
        start, _, end = pages.partition("-")
        start = int(start)
        end = int(end) if end else start
    except Exception:
        return fail("Use a valid PDF and pages like 2-5.")
    if start < 1 or end < start or end > total:
        return fail(f"Pages must be between 1 and {total}.")
    writer = PdfWriter()
    for i in range(start - 1, end):
        writer.add_page(reader.pages[i])
    return send_pdf(writer, "split.pdf")


@app.route("/images", methods=["POST"])
def images():
    files = [f for f in request.files.getlist("images") if f.filename]
    if not files:
        return fail("Choose at least 1 image.")
    try:
        pics = [Image.open(BytesIO(f.read())).convert("RGB") for f in files]
    except Exception:
        return fail("One of the files is not a valid image.")
    out = BytesIO()
    pics[0].save(out, format="PDF", save_all=True, append_images=pics[1:])
    out.seek(0)
    return send_file(out, as_attachment=True, download_name="images.pdf", mimetype="application/pdf")


@app.route("/rotate", methods=["POST"])
def rotate():
    f = request.files.get("pdf")
    angle = request.form.get("angle", "")
    if not f or not f.filename:
        return fail("Choose a PDF file.")
    if angle not in ("90", "180", "270"):
        return fail("Choose an angle.")
    try:
        reader = PdfReader(BytesIO(f.read()))
        writer = PdfWriter()
        for page in reader.pages:
            page.rotate(int(angle))
            writer.add_page(page)
    except Exception:
        return fail("This is not a valid PDF.")
    return send_pdf(writer, "rotated.pdf")


if __name__ == "__main__":
    app.run(debug=True)