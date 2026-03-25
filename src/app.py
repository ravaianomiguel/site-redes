from flask import Flask, request, redirect, flash, send_file, render_template
from graphImport.fromJson import read_json_graph
from graphExport.funcPicker import graph_to_file
import os
import uuid

app = Flask(__name__, template_folder="../templates", static_folder="../public")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "fileIO")

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = os.urandom(24)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/convert", methods=["POST"])
def convert():
    file = request.files.get("arquivo")

    if not file or file.filename == "":
        flash("Nenhum arquivo selecionado")
        return redirect(request.url)

    job_id = uuid.uuid4().hex

    in_path = os.path.join(app.config['UPLOAD_FOLDER'], f"in{job_id}.json")
    file.save(in_path)

    try:
        G = read_json_graph(in_path)
        out_path = graph_to_file(G, request.form["formato"], job_id, app.config['UPLOAD_FOLDER'])
    except ValueError as e:
        flash(str(e))
        return redirect(request.url)
    finally:
        if os.path.exists(in_path):
            os.remove(in_path)

    return send_file(
        out_path,
        as_attachment=True,
        download_name=os.path.basename(out_path),
    )