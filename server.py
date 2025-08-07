from flask import Flask, jsonify
import logging
from random import randint
import os

app = Flask(__name__)
filePath = os.environ.get('FILE_PATH', '/tmp/app.log')
appPort = os.environ.get('APP_PORT', 5000)

logging.basicConfig(
    filename=filePath,
    level=logging.DEBUG,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

def random_list():
    return [randint(0, 3333) for _ in range(10)]

@app.errorhandler(Exception)
def handle_exception(e):
    app.logger.exception("Unhandled exception occurred:")
    return jsonify({"error": "Internal Server Error"}), 500

@app.route('/', methods=['GET'])
def welcome():
    return "It works :)"

@app.route('/exception', methods=['GET'])
def exception():
    raise RuntimeError("This endpoint throws RuntimeError")

@app.route('/random', methods=['GET'])
def random_endpoint():
    return random_list()

@app.route('/data', methods=['GET'])
def data():
    app.logger.info("Serving /data endpoint")
    return jsonify({"message": "Hello from the other side.", "random": randint(0,2523)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=appPort, debug=True)