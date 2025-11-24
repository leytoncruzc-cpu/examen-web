from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1')
def ejercicio1_form():
    return render_template('ejercicio1.html')


@app.route('/ejercicio2')
def ejercicio2_form():
    return render_template('ejercicio2.html')


@app.route('/calcular_compras', methods=['POST'])
def calcular_compras():
    try:
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
    except:
        return render_template('resultado1.html',
                               nombre="Error",
                               total_sin=0,
                               descuento=0,
                               total_final=0)

    precio_tarro = 9000
    descuento_porcentaje = 0
    total_sin_descuento = cantidad * precio_tarro

    if 18 <= edad <= 30:
        descuento_porcentaje = 0.15
    elif edad > 30:
        descuento_porcentaje = 0.25

    monto_descuento = total_sin_descuento * descuento_porcentaje
    total_a_pagar = total_sin_descuento - monto_descuento

    return render_template('resultado1.html',
                           nombre=nombre,
                           total_sin=round(total_sin_descuento, 2),
                           descuento=round(monto_descuento, 2),
                           total_final=round(total_a_pagar, 2))


@app.route('/verificar_sesion', methods=['POST'])
def verificar_sesion():
    usuario = request.form['usuario']
    contrasena = request.form['contrasena']

    mensaje = "Usuario o contraseña incorrectos"

    if usuario == "juan" and contrasena == "admin":
        mensaje = "Bienvenido administrador juan"
    elif usuario == "pepe" and contrasena == "user":
        mensaje = "Bienvenido usuario pepe"

    return render_template('resultado2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)