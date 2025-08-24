import os
from flask import Flask, request, jsonify
from google.generativeai import configure, GenerativeModel

# Configure the Google AI client library
configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Define the AI model
model = GenerativeModel('gemini-1.5-pro')

# Define the Flask application
app = Flask(__name__)

# Define a route that handles POST requests
@app.route('/ask', methods=['POST'])
def ask_gemini():
    data = request.get_json()
    user_input = data.get('prompt')
    if not user_input:
        return jsonify({"error": "No prompt provided"}), 400

    try:
        response = model.generate_content(user_input)
        return jsonify({"result": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Start the server on port 8080 or the one defined by Render
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=os.environ.get('PORT', 8080))