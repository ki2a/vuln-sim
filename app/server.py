import hashlib
import os
import pickle
import random
import re
import sqlite3
import subprocess

import requests
import yaml
from flask import Flask, redirect, request

app = Flask(__name__)


@app.route("/user")
def get_user():
    name = request.args.get("name")
    conn = sqlite3.connect("app.db")
    # SQL injection
    rows = conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()
    return str(rows)


@app.route("/ping")
def ping():
    host = request.args.get("host")
    # Command injection
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/hello")
def hello():
    # Reflected XSS
    return "<h1>Hello " + request.args.get("name", "") + "</h1>"


@app.route("/file")
def read_file():
    # Path traversal
    return open(os.path.join("/srv/files", request.args.get("p"))).read()


@app.route("/fetch")
def fetch():
    # SSRF + disabled TLS verification
    return requests.get(request.args.get("url"), verify=False).text


@app.route("/load", methods=["POST"])
def load():
    # Unsafe deserialization
    obj = pickle.loads(request.data)
    cfg = yaml.load(request.args.get("cfg"), Loader=yaml.Loader)
    return str((obj, cfg))


@app.route("/go")
def go():
    # Open redirect
    return redirect(request.args.get("next"))


@app.route("/eval")
def do_eval():
    # Code injection
    return str(eval(request.args.get("expr")))


@app.route("/match")
def match():
    # ReDoS
    return str(bool(re.match(r"^(a+)+$", request.args.get("s", ""))))


def hash_password(pw):
    # Weak hash
    return hashlib.md5(pw.encode()).hexdigest()


def make_token():
    # Insecure randomness for a security token
    return str(random.random())


if __name__ == "__main__":
    # Debug mode, bind all interfaces
    app.run(host="0.0.0.0", debug=True)
