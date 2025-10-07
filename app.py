from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps

app = Flask(__name__)
app.secret_key = '2005' # Cambia esto en produccion

# Simulación de una base de datos de usuarios
users = {
    'admin': {'password': 'adminpass', 'role': 'admin'},
    'user': {'password': 'userpass', 'role': 'user'},
    'editor': {'password': 'editorpass', 'role': 'editor'}
}

# Login required (f)
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash('Por favor, inicia sesión para acceder a esta página.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username]['password'] == password:
            session['username'] = username
            session['role'] = users[username]['role']
            flash('Bienvenido, {}'.format(username), 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos.', 'error')
            return render_template('login.html')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('role', None)
    flash('Has cerrado sesión.', 'info')
    return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/ver-mapa')
@login_required
def ver_mapa():
    return redirect(url_for('mapa')) # Esto parece ser un error en la imagen, debería ser url_for('mapa') si no hay un endpoint 'mapa'

# Clear el mapa, con session
# @app.route('/ver-mapa') # Esto parece estar comentado o duplicado
# @login_required
# def ver_mapa_session():
#     if 'username' not in session: # == None:
#         return redirect(url_for('login'))
#     # El código original de las imágenes es confuso aquí, seguiré la estructura de las imágenes

# Clear el mapa con location
# @app.route('/mapa')
# @login_required
# def mapa(location=[-17.3990, -66.1570], zoom_start=15): # Error: los parámetros de ruta no se pueden definir así

@app.route('/mapa')
@login_required
def mapa(): # Intentaré inferir la estructura para que sea un código ejecutable en Flask
    # Lista de tiendas con sus datos
    tiendas = [
        {
            'nombre': 'Doña Filomena Delgado',
            'contacto': '77889944',
            'telefono': '77886699',
            'direccion': 'Tablada 4533, Villa Barrientos',
            'foto': 'tienda.jpg',
            'ubicacion': [-17.3930, -66.1570]
        },
        {
            'nombre': 'Abarrotes El Carmen',
            'contacto': 'Carmen Roja Galindo Km 2',
            'telefono': '665543310',
            'direccion': 'Av. Galindo Km 2',
            'foto': 'tienda_barrio.jpg',
            'ubicacion': [-17.3850, -66.1700]
        },
        {
            'nombre': 'Nina Remedios Andes',
            'contacto': 'Nina Quispe',
            'telefono': '70001234',
            'direccion': 'Av. America Este #345',
            'foto': 'tienda.jpg',
            'ubicacion': [-17.3980, -66.1420]
        },
        {
            'nombre': 'Tienda Don Pedro',
            'contacto': 'Pedro Flores',
            'telefono': '654321',
            'direccion': 'Calle Jordan #1234',
            'foto': 'tienda_pedro.jpg',
            'ubicacion': [-17.4050, -66.1610]
        },
        {
            'nombre': 'Mercado Central',
            'contacto': 'Maria Gutierrez',
            'telefono': '78901234',
            'direccion': 'AV. Ayacucho #887',
            'foto': 'tienda.jpg',
            'ubicacion': [-17.3925, -66.1480]
        },
        {
            'nombre': 'Almacén El Sol',
            'contacto': 'Rodolfo Mendoza',
            'telefono': '70767878',
            'direccion': 'Calle Sucre #785',
            'foto': 'tienda_rojo.jpg',
            'ubicacion': [-17.3880, -66.1550]
        },
        {
            'nombre': 'Tienda Doña Rosa',
            'contacto': 'Rosa Melindrez',
            'telefono': '79876543',
            'direccion': 'AV. Oquendo #232',
            'foto': 'tienda_verde.jpg',
            'ubicacion': [-17.4010, -66.1520]
        }
    ]

    # Prepara los datos para cada tienda
    totourl = url_for('static', filename='tienda_barrio.jpg')
    for tienda in tiendas:
        tienda['popup'] = f'''
        <div class="card" style="width: 18rem;">
            <img src="{url_for('static', filename=tienda['foto'])}" class="card-img-top" alt="{tienda['nombre']}" style="height: 200px; object-fit: cover;">
            <div class="card-body">
                <h5 class="card-title">{tienda['nombre']}</h5>
                <p class="card-text">
                    Contacto: {tienda['contacto']}<br>
                    Teléfono: {tienda['telefono']}<br>
                    Dirección: {tienda['direccion']}
                </p>
                <a href="#" class="btn btn-primary" onclick="alert('¡Pedimos a {tienda['nombre']}!')">Pedir</a>
            </div>
        </div>
        '''

    # Crear el mapa (estructura simplificada ya que Fólium no es visible)
    # m = folium.Map(location=[-17.3990, -66.1570], zoom_start=15, tiles="OpenStreetMap", max_width="100%")

    # for idx, tienda in enumerate(tiendas):
        # folium.Marker(
        #     location=[tienda['ubicacion'][0], tienda['ubicacion'][1]],
        #     popup=folium.Popup(tienda['popup'], max_width=300),
        #     tooltip=tienda['nombre'],
        #     icon=folium.Icon(color='red', icon='shopping-cart', prefix='fa')
        # ).add_to(m)

    # map_html = m._repr_html_()

    # Retornar la plantilla HTML (asumiendo que hay una plantilla mapa.html o similar)
    return render_template('mapa.html', mapa_data=tiendas) # Reemplazado por tiendas

@app.route('/mapa.html')
@login_required
def mapa_html():
    return render_template('mapa.html')

@app.route('/pedido/<nombre>')
@login_required
def pedido(nombre):
    # La lógica para un pedido no está en el código visible, pero se infiere.
    flash(f"Pedido a {nombre} en proceso.", 'info')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)