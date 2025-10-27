from flask import Flask, render_template
import config
from conexion_articulos import conexion_articulos
from Departamento import  Conexion_departamento
from extenciones import db
##Importa el módulo secrets de PythonEs un módulo especial para generar datos aleatorios segurosDiseñado específicamente para seguridad (contraseñas, tokens, claves secretas)
import secrets
##clave secreta generada aleatoriamente



app = Flask(__name__, template_folder="template")
##app = Flask(__name__)
app.config['SECRET_KEY'] = 'd4f3a2e9c8b7f1a6e5d4c3b2a1f0e9d8' # Clave secreta fija para sesiones y formularios
app.config.from_object(config)
db.init_app(app)

@app.route('/')
def index():
    return render_template('base.html')

##muestra los datos de los articulos

app.register_blueprint(conexion_articulos)

##muestra los datos de los departamentos
app.register_blueprint(Conexion_departamento)


if __name__ == "__main__":
    app.run(debug=True)




