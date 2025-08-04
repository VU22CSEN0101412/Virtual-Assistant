# from flask import Flask, render_template, request, jsonify
# import google.generativeai as genai

# app = Flask(__name__)

# # Configure Gemini API
# GENAI_API_KEY = "AIzaSyB7WcazcUnjOPRsyhL-_y6xNjeZnfHxAFI"  # Replace with your API Key
# genai.configure(api_key=GENAI_API_KEY)

# @app.route('/')
# def home():
#     return render_template("vyshu.html")


import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/review": {"origins": "*"}})  # Enable CORS only for /review
# Configure Gemini AI with API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)
print("Loaded API Key:", os.getenv("GEMINI_API_KEY"))  # Debugging

@app.route('/review', methods=['POST'])
def review_code():
    try:
        data = request.json
        user_code = data.get("code", "")
        print(f"Received code: {user_code}")  # Logs received code for debugging

        if not user_code:
            print("No code provided")  # Log if no code is provided
            return jsonify({"error": "No code provided"}), 400

        # Send request to Gemini API
        print("Sending request to Gemini API...")
        model = genai.GenerativeModel("gemini-1.5-pro-latest")
        prompt = f"Review the following Python code and suggest improvements:\n\n{user_code}"
        response = model.generate_content(prompt)
        
        if hasattr(response, 'text'):
            ai_suggestions = response.text

        else:
            ai_suggestions = "No suggestions available."


        return jsonify({"suggestions": ai_suggestions})

    except Exception as e:
        print(f"Error: {str(e)}")  # Log any exceptions
        return jsonify({"error": str(e)})



if __name__ == '__main__':
    app.run(debug=True)