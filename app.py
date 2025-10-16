from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')  # Carga index.html desde /templates

if __name__ == "__main__":
    # Render necesita que escuche en 0.0.0.0 y puerto 5000
    app.run(host='0.0.0.0', port=5000)
