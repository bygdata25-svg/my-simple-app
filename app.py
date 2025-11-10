from flask import Flask, jsonify

app = Flask(__name__)

# Leer la versión del archivo version.txt
def get_version():
    try:
        with open("version.txt", "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return "unknown"

@app.route("/")
def home():
    return jsonify({
        "message": "Hola desde tu Cloud App 🚀",
        "version": get_version()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
