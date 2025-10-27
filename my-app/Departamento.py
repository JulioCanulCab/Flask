from flask import Blueprint, render_template, request, flash, url_for, redirect
from extenciones import db

class Departamento(db.Model):
    __tablename__ = 'Departamento'
    CodigoDepto = db.Column(db.String(10), primary_key=True)
    Descripcion = db.Column(db.String(100))
    Localizacion = db.Column(db.String(100))
    Extencion = db.Column(db.String(10))
    CodigoEmpleado = db.Column(db.Integer)
    Proveedor = db.Column(db.String(100))
    Personas = db.Column(db.Integer)
    SueldoGlobal = db.Column(db.Numeric(18,4))



Conexion_departamento = Blueprint('Conexion_departamento', __name__, url_prefix='/departamento')


@Conexion_departamento.route('/', methods=['GET', 'POST'])
def obtener_departamentos():
    departamento = request.form.get('departamentos', '')
    ##filtro para traer todos los departamntos al realizar una busqueda
    todos_departamentos = Departamento.query.all()
    
    
    if departamento:  # si el usuario escribió algo
        codigo_departamentos = Departamento.query.filter(Departamento.CodigoDepto == departamento).all()
    else:
        ##regresa toddos los departamentos al terminar de realizar la busqueda
        codigo_departamentos = todos_departamentos

    return render_template('tabla_Departamento.html', codigo_departamentos=codigo_departamentos, todos_departamentos=todos_departamentos, departamento=departamento)






@Conexion_departamento.route('/agregar', methods=['GET', 'POST'])
def agregar_departamento():
    if request.method == 'POST':
        
        try:

            codigo = request.form.get('CodigoDepto','').strip()
            Personas = request.form.get('Personas','').strip()


        

            if not codigo:
                flash('❌ El código del departamento es obligatorio.')
                return redirect(url_for('Conexion_departamento.agregar_departamento'))
            
            if not codigo == '' and (not request.form.get('CodigoDepto').isdigit() or int(request.form.get('CodigoDepto')) < 0):
                flash('El codigo departamento tiene que ser mayor a 0')
                return redirect(url_for('Conexion_departamento.agregar_departamento'))

            
            if Departamento.query.get(codigo):
                flash('❌ El código del departamento ya existe.')
                return redirect(url_for('Conexion_departamento.agregar_departamento'))
            
            if not Personas == '' and (not request.form.get('Personas').isdigit() or int(request.form.get('Personas')) < 0):
                flash('❌ El campo Personas debe ser un número positivo.')
                return redirect(url_for('Conexion_departamento.agregar_departamento'))
            
            nuevo_departamento = Departamento(
                CodigoDepto=codigo,
                Descripcion=request.form.get('Descripcion', '').strip(),##.strip() elimina espacios en blanco al inicio y finalSi el usuario escribe "  Ventas  " → se guarda como "Ventas"
                Localizacion=request.form.get('Localizacion', '').strip(),
                Extencion=request.form.get('Extencion', '').strip(),
                CodigoEmpleado=request.form.get('CodigoEmpleado') or None,##Con or None (para números):
                Proveedor=request.form.get('Proveedor', '').strip(),
                Personas=request.form.get('Personas') or None,
                SueldoGlobal=request.form.get('SueldoGlobal') or None

                
            )
            

            db.session.add(nuevo_departamento)
            db.session.commit()

             ##agrega mensaje 
            flash('✅ Departamento agregado exitosamente')
            return redirect(url_for('Conexion_departamento.obtener_departamentos'))
        
        except Exception as e:
            db.session.rollback()

            flash(f'❌ Error al agregar: {str(e)}')
            return redirect(url_for('Conexion_departamento.obtener_departamentos'))
        
  
    return render_template('agregar_departamento.html')