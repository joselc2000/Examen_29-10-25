# INSTALACIÓN DE FLASK:
# 1. cd C:/Users/TuUsuario/Documents/Flask_
# 2. python -m venv venv
# 3. venv\Scripts\activate
# 4. pip install flask
# 5. pip show flask
# 6. python app.py
"""
Examen Unidad III 
Autor: Jose Manuel Martinez Suarez
Fecha: 29/10/25

Descripción:
Objetivo del examen
Desarrollar una API básica con Flask que permita:

Crear un diccionario de dispositivos de red.
Agregar nuevos dispositivos.
Modificar dispositivos existentes.
Mostrar un listado de todos los dispositivos en formato HTML, 
donde cada dispositivo se muestre en un <div> con nombre, 
descripción y características

Requisitos técnicos

Usar Flask.
Usar un diccionario como estructura principal de almacenamiento.
Implementar al menos tres rutas:

GET /dispositivos_html: muestra todos los dispositivos en HTML.
POST /dispositivos: agrega un nuevo dispositivo.
PUT /dispositivos/<id>: modifica un dispositivo existente.

Ejemplo del Diccionario de dispositivos: 
{
  "id": "router01",
  "nombre": "Router Principal",
  "descripcion": "Router de borde para salida a Internet",
  "ip": "192.168.1.1",
  "mac": "00:1A:2B:3C:4D:5E",
  "ubicacion": "Sala de servidores",
  "tipo": "Router",
  "otros": ""
}

Recuerda tener al menos 3 commits en tu repositorio. 

Para puntos extra
Puedes ocupar css para añadir puntos a tu examen, perzonalizalo con estilos como el siguiente:
<style>
    .dispositivo {
        border: 1px solid #ccc;
        padding: 10px;
        margin: 10px;
    }
</style>

Puntos extra para añador formula en el cmapo de otros
la formula es la siguente: 

último octeto de la IP * 3 + longitud del nombre del dispositivo + ":" + nombre (Cambiando los espacios por _)

"""
from flask import Flask, jsonify, render_template_string, request, redirect, url_for

app = Flask(__name__)

@app.route('/dispositivos_html', methods=['GET'])
def test():
    diccionario=    {
    "id": "router01",
    "nombre": "Router Principal",
    "descripcion": "Router de borde para salida a Internet",
    "ip": "192.168.1.1",
    "mac": "00:1A:2B:3C:4D:5E",
    "ubicacion": "Sala de servidores",
    "tipo": "Router",
    "otros": ""
    }
    html=f"""
    <div class="dispositivo">
        <h2>{diccionario['nombre']}</h2>
        <p>Descripción:</strong> {diccionario['descripcion']}</p>
        <p>IP:</strong> {diccionario['ip']}</p>
        <p>MAC:</strong> {diccionario['mac']}</p>
        <p>Ubicación:</strong> {diccionario['ubicacion']}   
        <p>Tipo:</strong> {diccionario['tipo']}</p>
        <p>Otros:</strong> {diccionario['otros']}</p>
    </div>"""
    return html
    
if __name__ == '__main__':
    app.run(debug=True)