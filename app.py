from flask import Flask, jsonify
from flask import request
from src.repositories import BookRepository

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Manga Library<h1>"

@app.route("/api/author/<book_id>", methods = ['GET'])
def get_author(book_id):
    book_author = BookRepository.get_author(book_id)
    return jsonify(
        author=book_author
    )