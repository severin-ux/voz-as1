from flask import Flask, request, Response
import edge_tts

app = Flask(__name__)
VOZ = "es-US-AlonsoNeural"

@app.route("/")
def ping():
    return "AS-1 OK", 200

@app.route("/hablar")
def hablar():
    texto = request.args.get("texto", "Sistemas en linea.")
    comunicar = edge_tts.Communicate(texto, VOZ, rate="+12%", pitch="-8Hz")

    audio_bytes = b""
    for chunk in comunicar.stream_sync():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]

    return Response(
        audio_bytes,
        mimetype="audio/mpeg",
        headers={"Content-Length": str(len(audio_bytes))}
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

