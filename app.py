from flask import Flask, request, Response
import edge_tts

app = Flask(__name__)

# Alonso: español neutro sin acento marcado, ajustado grave y ágil estilo JARVIS
VOZ = "es-US-AlonsoNeural"

@app.route("/")
def ping():
    return "AS-1 OK", 200

@app.route("/hablar")
def hablar():
    texto = request.args.get("texto", "Sistemas en linea.")
    comunicar = edge_tts.Communicate(texto, VOZ, rate="+12%", pitch="-8Hz")

    def generar_stream():
        for chunk in comunicar.stream_sync():
            if chunk["type"] == "audio":
                yield chunk["data"]

    return Response(generar_stream(), mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

