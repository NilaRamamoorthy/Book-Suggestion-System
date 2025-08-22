from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Dummy book data
BOOKS = [
    {"title": "The Alchemist", "author": "Paulo Coelho", "year": 1988, "desc": "A journey of self-discovery."},
    {"title": "Atomic Habits", "author": "James Clear", "year": 2018, "desc": "Build good habits and break bad ones."},
    {"title": "1984", "author": "George Orwell", "year": 1949, "desc": "A dystopian novel about surveillance."},
    {"title": "The Pragmatic Programmer", "author": "Andrew Hunt", "year": 1999, "desc": "Best practices for software developers."},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "year": 2011, "desc": "A brief history of humankind."},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/book/suggest")
def suggest_book():
    book = random.choice(BOOKS)
    return jsonify(book)

if __name__ == "__main__":
    app.run(debug=False)
