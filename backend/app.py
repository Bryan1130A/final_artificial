from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from utils.prediction import predecir_imagen
from utils.agent import consultar_openai

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    texto_usuario = request.form.get('text', '')

    tiene_archivo = 'file' in request.files and request.files['file'].filename != ''

    try:
        if tiene_archivo:
            file = request.files['file']

            clase, confianza = predecir_imagen(file)
            nombre_clase = clase.split(': ', 1)[-1]

            prompt_vision = (
                f"El usuario subió una imagen. El modelo de clasificación local la identificó como: "
                f"'{nombre_clase}' con una confianza del {confianza:.2f}%. "
                f"Mensaje adicional del usuario: {texto_usuario if texto_usuario else 'Analiza esta imagen'}"
            )

            respuesta_ia = consultar_openai(prompt_vision, tipo_agente="vision")

            return jsonify({
                'clase': nombre_clase,
                'confianza': f"{confianza:.2f}%",
                'respuesta_agente': respuesta_ia
            })
        
        else:
          
            tipo_agente = "presupuesto" if ("presupuesto" in texto_usuario.lower() or "$" in texto_usuario) else "recomendador"

            respuesta_ia = consultar_openai(texto_usuario, tipo_agente=tipo_agente)

            return jsonify({
                'respuesta_agente': respuesta_ia
            })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)