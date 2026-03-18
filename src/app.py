from flask import Flask, request, redirect, flash, send_file
from flask import render_template
from graphImport.fromJson import *
from graphExport.funcPicker import *
import os

app = Flask(__name__, template_folder="../templates", static_folder="../public")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "fileIO")
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

inid = 0
outid = 0

@app.route("/")
def home():
  return render_template("home.html")

@app.route("/convert", methods=["POST"])
def convert():
  global inid, outid
  inid += 1
  outid += 1
  file = request.files["arquivo"]
  if file.filename == '':
    flash('Nenhum arquivo selecionado')
    return redirect(request.url)
  file.save(os.path.join(app.config['UPLOAD_FOLDER'], f"in{inid}.json"))
  G = read_json_graph(os.path.join(app.config['UPLOAD_FOLDER'], f"in{inid}.json"))
  ext = graph_to_file(G,request.form["formato"],outid)
  return send_file(os.path.join(app.config['UPLOAD_FOLDER'], f"out{outid}{ext}"))