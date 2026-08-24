from flask import Flask, url_for, redirect
import os

def index():
    return redirect(url_for('static', filename='index.html'))

folder = os.getcwd()
app = Flask(__name__, static_folder=folder)

app.add_url_rule('/', 'index', index)

if __name__ == "__main__":
    app.run()