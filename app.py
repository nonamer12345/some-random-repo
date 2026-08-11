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


if __name__ == "__main__":

    app.run(host='127.0.0.1', port=5002, debug=True)
