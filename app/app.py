from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from prometheus_client import make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from prometheus_client import REGISTRY

app = Flask(__name__)

REQUEST_COUNT = Counter(
    'app_requests_total',
    'Total number of application requests'
)

@app.route('/')
def home():
    REQUEST_COUNT.inc()
    return jsonify({
        "application": "DevOps Demo Application",
        "status": "Running",
        "version": "1.0"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/metrics')
def metrics():
    return generate_latest(REGISTRY), 200, {
        'Content-Type': CONTENT_TYPE_LATEST
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
