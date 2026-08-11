import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
from langchain_groq import ChatGroq


load_dotenv()

os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')

app = Flask(__name__)
CORS(app)

llm = ChatGroq(model='openai/gpt-oss-120b', temperature=0.0)


@app.route('/')
def home():
    return "hello world!"

@app.route('/query', methods=['GET', 'POST'])
def query():
    if request.method == 'GET':
        prompt = request.args.get('query',  '')
    elif request.method == 'POST':
        data = request.get_json()
        prompt = data.get('query', '')
    
    if not prompt:
        return jsonify({'error': 'No query provided'}), 400
    
    try:
        response = llm.invoke(prompt)
        return jsonify({'query': prompt, 'response': response.content})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == "__main__":

    app.run(host='127.0.0.1', port=5002, debug=True)
