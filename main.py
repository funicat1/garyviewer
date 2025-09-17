from flask import Flask,redirect
import garyapi
app = Flask(__name__)
Goober = garyapi.Goober
Gary = garyapi.Gary

@app.route("/goober<number>.jpg")
def goober(number):
    return Goober.get(number)

@app.route("/gary<number>.jpg")
def gary(number):
    return Gary.get(number)

@app.route("/garysearch")
def garysearch():
    return open("garysearch.html").read()

@app.route("/goobersearch")
def goobersearch():
    return open("goobersearch.html").read()

@app.route("/randomgary")
def randomgary():
    return redirect(f"/pages/gary{Gary.random()}")
@app.route("/randomgoober")
def randomgoober():
    return redirect(f"/pages/goober{Goober.random()}")

@app.route('/pages/gary<number>')
def page_gary(number):
    return open("gary.html","r").read().replace("{number}",number)

@app.route('/pages/goober<number>')
def page_goober(number):
    return open("goober.html","r").read().replace("{number}",number)


@app.route("/")
def index():
    return open("index.html","r").read()

app.run(host="0.0.0.0",debug=True)