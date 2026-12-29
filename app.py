import random
import os
import json
from flask import Flask, request, render_template, session

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]

RATE_UP = "Hoshino" # Will change later

with open("students.json", encoding="utf-8") as f:
    students = json.load(f)

def names_with(stars):
    return [
        s["Name"]
        for s in students
        if s["StarGrade"] == stars
        and s["IsReleased"][1]
        and s["IsLimited"] == 0
        and s["Name"] != RATE_UP
    ]

STUDENTS_1 = names_with(1)
STUDENTS_2 = names_with(2)
OTHER_3 = names_with(3)



def pull():
    result = random.choices([1,2,3], weights=[78.5,18.5,3])
    return result[0]

def guaranteed_pull():
    result = random.choices([2,3], weights=[97,3])
    return result[0]

def describe(star):
    if star == 1:
        return (1, random.choice(STUDENTS_1))
    if star == 2:
        return (2, random.choice(STUDENTS_2))
    if random.random() < 0.7 / 3:
        return (3, RATE_UP)
    return (3, random.choice(OTHER_3))

def recruit(i):
    session["charge"]
    session["featured_count"]
    session["charge"] += 1

    if session["charge"] == 200:
        name = (3, RATE_UP)
    elif session["charge"] == 100:
        if random.random() < 0.5:
            name = (3, RATE_UP)
        else:
            name = (3, random.choice(OTHER_3))
    elif i == 9:
        name = describe(guaranteed_pull())
    else:
        name = describe(pull())

    if name[1] == RATE_UP:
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