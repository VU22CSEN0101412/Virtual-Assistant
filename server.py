
import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Gemini AI with API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        # ✅ FIXED: Use an instance of GenerativeModel
        model = genai.GenerativeModel("gemini-1.5-pro-latest")  

        response = model.generate_content(user_message)

        # Extract response text safely
        reply = response.text if hasattr(response, 'text') else "Sorry, I couldn't understand that."

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True)
