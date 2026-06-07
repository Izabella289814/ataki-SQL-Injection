from flask import Flask, request

app = Flask(__name__)

@app.route("/login", methods=["GET", "POST"])
def login():
    username = request.form.get("username", "")
    return f"Login attempt: {username}"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)