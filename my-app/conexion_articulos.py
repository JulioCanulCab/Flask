from flask import Blueprint, render_template, request , redirect, url_for
from extenciones import db


# Modelo Articulo
class Articulo(db.Model):
    __tablename__ = 'Articulos'
    CodigoArticulo = db.Column(db.Integer, primary_key=True)
    CodigoTipoAlmacen = db.Column(db.String(10))
    CodigoProveedor = db.Column(db.String(10))
    CodigoTipoInspeccion = db.Column(db.String(10))
    CodigoFamilia = db.Column(db.String(10))
    CodigoUnidad = db.Column(db.String(10))
    CodigoCategoria = db.Column(db.String(10))
    Desviacion = db.Column(db.Boolean)
    PrecioArticuloProveedor = db.Column(db.Numeric(18,4))
    TiempoRotacion = db.Column(db.Integer)
    Obsolecencia = db.Column(db.Integer)
    F2080 = db.Column(db.Boolean)
    FechaAlta = db.Column(db.DateTime)
    ConsumoMInicial = db.Column(db.Numeric(18,4))
    Comprador =db.Column(db.String(10))

# Crear blueprint
conexion_articulos = Blueprint('conexion_articulos', __name__, url_prefix='/articulos')

@conexion_articulos.route('/',methods=['GET','POST'])
def obtener_articulos():
    codigo = request.form.get('codigo', '')

    if codigo:  # si el usuario escribió algo
        articulos = Articulo.query.filter(Articulo.CodigoArticulo == codigo).all()
    else:
        articulos = Articulo.query.all()

    return render_template('tabla.html', articulos=articulos, codigo=codigo)



## trae la codigo de la anterior busqueda
@conexion_articulos.route('/actualizar/<string:codigo>', methods=['GET', 'POST'])

def editar_articulo(codigo):
    articulo = Articulo.query.get_or_404(codigo)

    if request.method == 'POST':
        # Actualizar los valores desde el formulario
        articulo.Comprador = request.form.get('Comprador')
        db.session.commit()
        return redirect(url_for('conexion_articulos.obtener_articulos'))

    # muestra el formulario 
    return render_template('Actualizacion.html', articulo=articulo)