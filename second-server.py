from flask import Flask
import requests
import logging
import os

app = Flask(__name__)

filePath = os.environ.get('FILE_PATH', '/tmp/app.log')
appPort = os.environ.get('APP_PORT', 5001)
secondServiceNetwork = os.environ.get('SERVICE_NETWORK', 'server1')
secondServicePort = os.environ.get('SERVICE_PORT', 5000)

logging.basicConfig(
    filename=filePath,
    level=logging.DEBUG,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

@app.route('/', methods=['GET'])
def welcome():
    return "Everything works from second service as well"

@app.route('/server-data', methods=['GET'])
def get_server_data():
    try:
        res = requests.get(f"http://{secondServiceNetwork}:{secondServicePort}/data")  # service name = hostname in Docker network
        data = res.json()
        return f"Service B received: {data['message']} with random number: {data['random']}"
    except Exception as e:
        return f"Error contacting service A: {e}"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=appPort, debug=True)