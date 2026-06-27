from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "ferreteria123"

# Usuario administrador
USUARIO = "admin"
CONTRASENA = "1234"

# Lista de productos (sin base de datos)
productos = [
    {
        "nombre": "Martillo",
        "precio": "S/ 35",
        "imagen": "https://images.unsplash.com/photo-1504148455328-c376907d081c?w=600"
    },
    {
        "nombre": "Taladro",
        "precio": "S/ 280",
        "imagen": "https://images.unsplash.com/photo-1581092580497-e0d23cbdf1dc?w=600"
    }
]

# Página principal
@app.route("/")
def inicio():
    return render_template("index.html", productos=productos)

# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        contrasena = request.form["contrasena"]

        if usuario == USUARIO and contrasena == CONTRASENA:
            session["admin"] = True
            return redirect("/admin")

    return render_template("login.html")

# Panel administrador
@app.route("/admin", methods=["GET", "POST"])
def admin():

    if "admin" not in session:
        return redirect("/login")

    if request.method == "POST":

        nombre = request.form["nombre"]
        precio = request.form["precio"]
        imagen = request.form["imagen"]

        productos.append({
            "nombre": nombre,
            "precio": precio,
            "imagen": imagen
        })

    return render_template("admin.html", productos=productos)

# Eliminar producto
@app.route("/eliminar/<int:id>")
def eliminar(id):

    if "admin" not in session:
        return redirect("/login")

    if id < len(productos):
        productos.pop(id)

    return redirect("/admin")

# Cerrar sesión
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)