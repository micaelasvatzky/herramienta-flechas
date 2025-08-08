from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)  # Permitir CORS para desarrollo

# Variables globales para almacenar el estado
ultima_flecha = None
historial_flechas = []  # Lista para mantener el historial de flechas

@app.route('/set_arrow', methods=['POST'])
def set_arrow():
    global ultima_flecha, historial_flechas
    data = request.get_json()
    arrow = data.get('arrow')
    
    if arrow in ['up', 'down', 'left', 'right']:
        ultima_flecha = arrow
        historial_flechas.append(arrow)  # Agregar al historial
        return jsonify({'success': True, 'arrow': arrow}), 200
    return jsonify({'error': 'Invalid arrow'}), 400

@app.route('/get_arrow', methods=['GET'])
def get_arrow():
    return jsonify({
        'arrow': ultima_flecha,
        'historial': historial_flechas
    })

@app.route('/get_historial', methods=['GET'])
def get_historial():
    return jsonify({'historial': historial_flechas})

# Rutas para servir los HTML
@app.route('/')
def index():
    return send_from_directory('.', 'usuario.html')

@app.route('/usuario')
def usuario():
    return send_from_directory('.', 'usuario.html')

@app.route('/anfitrion')
def anfitrion():
    return send_from_directory('.', 'anfitrion.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
