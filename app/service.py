from flask import Flask, jsonify, request
import logging
import os

app = Flask(__name__)

# Setup basic logging
logging.basicConfig(level=logging.INFO)

# Global state
service_running = {"status": False}

@app.route('/start', methods=['POST'])
def start_service():
    os.system("docker-compose up -d")
    if service_running["status"]:
        return jsonify({"message": "Service is already running."}), 400

    service_running["status"] = True
    app.logger.info("Service started")
    return jsonify({"message": "Service started successfully."}), 200

@app.route('/stop', methods=['POST'])
def stop_service():
    os.system("docker-compose down")
    if not service_running["status"]:
        return jsonify({"message": "Service is not running."}), 400

    service_running["status"] = False
    app.logger.info("Service stopped")
    
    shutdown = request.environ.get('werkzeug.server.shutdown')
    if shutdown is None:
        return jsonify({"message": "Unable to shut down server programmatically."}), 500
    
    shutdown()
    return jsonify({"message": "Service stopped successfully."}), 200

if __name__ == '__main__':
    app.run(debug=True)
