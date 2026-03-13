from flask import Flask
from flask import render_template
from graphImport.fromJson import *
app = Flask(__name__, template_folder="../templates", static_folder="../public")

@app.route("/")
def hello_world():
  return render_template("home.html")

@app.route("/hi")
def hi_world():
  return sayHi()