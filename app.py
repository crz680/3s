from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# LOGIN PAGE
@app.route("/")
def home_login():
    return render_template("index.html")

# LOGIN POST
@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario")
    senha = request.form.get("senha")
    return render_template("home.html", usuario=usuario)

# SIGNUP PAGE
@app.route("/signup")
def signup():
    return render_template("signup.html")

# SIGNUP POST
@app.route("/signup", methods=["POST"])
def register():
    usuario = request.form.get("usuario")
    email = request.form.get("email")
    senha = request.form.get("senha")
    return redirect(url_for("home_login"))

if __name__ == "__main__":
    app.run(debug=True)