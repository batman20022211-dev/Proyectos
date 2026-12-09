from flask import Flask, render_template

app = Flask(__name__)

PROYECTOS = [
    {"nombre": "Ofrenda interactiva", "icono": "🕯️", "url": "https://ofrenda-interactiva-7xrm.onrender.com/"},
    {"nombre": "Lapbook", "icono": "📚", "url": "https://lapbook-j161.onrender.com/"},
    {"nombre": "Inicio de sesión", "icono": "🔐", "url": "https://inicio-de-sesion-jtyy.onrender.com/"},
    {"nombre": "Agenda de contactos", "icono": "📒", "url": "https://agenda-contactos-be7w.onrender.com/login?next=%2F"},
    {"nombre": "Formularios", "icono": "📝", "url": "https://formularios-mpmp.onrender.com/cuenta/login"},
    {"nombre": "Tarjeta navideña", "icono": "🎄", "url": "https://tarjeta-navide-a.onrender.com"},
    {"nombre": "Activate + Chimal", "icono": "🏃", "url": "https://activate-chimal-c4ix.onrender.com"},
    {"nombre": "Ecoreto", "icono": "🌱", "url": "https://ecoreto-a02o.onrender.com"},
]

@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/links')
def links():
    return render_template('links.html', proyectos=PROYECTOS)

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
