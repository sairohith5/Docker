from flask import Flask
import os

app = Flask(__name__)

FILE_PATH = "/data/output.txt"

@app.route("/")
def write_file():
    with open(FILE_PATH, "a") as f:
        f.write("New request logged\n")
    return "Data written to file!"

@app.route("/read")
def read_file():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            return f.read()
    return "No data found"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)