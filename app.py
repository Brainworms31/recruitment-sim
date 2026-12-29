import random
import os
from flask import Flask, request, render_template, session

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]

RATE_UP = "Hoshino"
OTHER_3 = ["Hina", "Iori"]

def pull():
    result = random.choices([1,2,3], weights=[78.5,18.5,3])
    return result[0]

def guaranteed_pull():
    result = random.choices([2,3], weights=[97,3])
    return result[0]

def describe(star):
    if star != 3:
        return f"{star}★"
    if random.random() < 0.7 / 3:
        return RATE_UP
    return random.choice(OTHER_3)

def recruit(i):
    session["charge"]
    session["featured_count"]
    session["charge"] += 1

    if session["charge"] == 200:
        name = RATE_UP
    elif session["charge"] == 100:
        if random.random() < 0.5:
            name = RATE_UP
        else:
            name = random.choice(OTHER_3)
    elif i == 9:
        name = describe(guaranteed_pull())
    else:
        name = describe(pull())

    if name == RATE_UP:
        session["charge"] = 0
        session["featured_count"] += 1
    return name

def ten_pull():
    session["spent"]
    session["spent"]+= 1200
    return [recruit(i) for i in range(10)]

@app.route("/", methods=["GET", "POST"])
def home():
    session.setdefault("charge", 0)
    session.setdefault("spent", 0)
    session.setdefault("featured_count", 0)
    names = []
    if request.method == "POST":
        if request.form["action"] == "recruit":
            names = ten_pull()
        elif request.form["action"] == "reset":
            session["charge"] = 0
            session["spent"] = 0
            session["featured_count"] = 0
    return render_template("index.html", names=names, charge=session["charge"], spent=session["spent"], featured_count=session["featured_count"])