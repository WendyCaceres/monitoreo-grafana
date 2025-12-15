from flask import Flask
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

# Métrica personalizada
REQUEST_COUNT = Counter('http_requests_total', 'Total de solicitudes HTTP', ['method', 'endpoint'])

@app.route('/')
def index():
    print(a)
    REQUEST_COUNT.labels(method='GET', endpoint='/').inc()
    return "Hola, mundo!

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': 'text/plain; charset=utf-8'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)