import json
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
# Enable CORS for all routes to allow browser requests
CORS(app)

@app.route('/', methods=['GET'])
def index():
    return jsonify({
        'status': 'online',
        'message': 'Middleman API is running!',
        'endpoint': '/api/send'
    }), 200

@app.route('/health', methods=['GET'])
def health():
    return "OK", 200

@app.route('/api/send', methods=['POST'])
def send_message():
    data = request.get_json()
    if not data:
        return jsonify({'message': 'No JSON data provided'}), 400

    message = data.get('message')
    project_id = data.get('projectId')
    lovable_cookie = data.get('lovableCookie')

    if not all([message, project_id, lovable_cookie]):
        return jsonify({'message': 'Missing required parameters: message, projectId, or lovableCookie'}), 400

    # Prepare the request to Lovable's internal API
    lovable_url = f"https://lovable.dev/api/projects/{project_id}/messages"
    headers = {
        "Content-Type": "application/json",
        "Cookie": lovable_cookie,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    payload = {
        "content": message
    }

    try:
        # Forward the request to Lovable
        response = requests.post(lovable_url, headers=headers, json=payload)
        
        # Return the same status code and response from Lovable
        return response.content, response.status_code, {'Content-Type': 'application/json'}
    except Exception as e:
        return jsonify({'message': str(e)}), 500

if __name__ == '__main__':
    # Render provides the PORT environment variable
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
