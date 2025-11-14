import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

# Configure Gemini API
os.environ["GOOGLE_API_KEY"] = "AIzaSyBf9yZgtnCCs1UXj7p2No32EWitI8Q5chE"  # <-- Replace with your API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL_NAME = "gemini-2.5-pro"

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

def call_gemini(prompt):
    try:
        response = genai.GenerativeModel(MODEL_NAME).generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f'⚠️ Error: {str(e)}'

# Translator
@app.route('/translate', methods=['POST'])
def translate():
    text = request.form.get('text', '').strip()
    target = request.form.get('target', 'English')
    if not text:
        return jsonify({'translated_text': '⚠️ Please enter text.'})
    prompt = f"Translate the following text to {target}:\n{text}"
    return jsonify({'translated_text': call_gemini(prompt)})

# Summarizer
@app.route('/summarize', methods=['POST'])
def summarize():
    text = request.form.get('text', '').strip()
    if not text:
        return jsonify({'summary': '⚠️ Please enter text.'})
    prompt = f"Summarize this text concisely:\n{text}"
    return jsonify({'summary': call_gemini(prompt)})

# Proofreader
@app.route('/proofread', methods=['POST'])
def proofread():
    text = request.form.get('text', '').strip()
    if not text:
        return jsonify({'proofread_text': '⚠️ Please enter text.'})
    prompt = f"Proofread this text (grammar, punctuation, spelling):\n{text}"
    return jsonify({'proofread_text': call_gemini(prompt)})

# Writer
@app.route('/write', methods=['POST'])
def write():
    topic = request.form.get('topic', '').strip()
    style = request.form.get('style', 'formal')
    if not topic:
        return jsonify({'written_text': '⚠️ Please enter a topic.'})
    prompt = f"Write a {style} paragraph about: {topic}"
    return jsonify({'written_text': call_gemini(prompt)})

# Rewriter
@app.route('/rewrite', methods=['POST'])
def rewrite():
    text = request.form.get('text', '').strip()
    style = request.form.get('style', 'formal')
    if not text:
        return jsonify({'rewritten_text': '⚠️ Please enter text.'})
    prompt = f"Rewrite the following text in {style} style, keeping meaning same:\n{text}"
    return jsonify({'rewritten_text': call_gemini(prompt)})

if __name__ == '__main__':
    app.run(debug=True)
