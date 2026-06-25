from flask import Flask, request, jsonify

app = Flask(__name__)

books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John Doe"
    }
]

# CREATE
@app.route('/books', methods=['POST'])
def create_book():
    data = request.get_json()

    #  Validate JSON exists
    if not data:
        return jsonify({"error": "Request must be JSON"}), 400

    #  Validate required fields
    if "title" not in data or "author" not in data:
        return jsonify({"error": "title and author are required"}), 400

    book = {
        "id": len(books) + 1,
        "title": data["title"],
        "author": data["author"]
    }

    books.append(book)

    return jsonify({
        "message": "Book created",
        "book": book
    }), 201


# READ ALL
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books), 200


# READ ONE
@app.route('/books/<int:id>', methods=['GET'])
def get_book(id):
    book = next((b for b in books if b["id"] == id), None)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    return jsonify(book), 200


# UPDATE
@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    book = next((b for b in books if b["id"] == id), None)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    data = request.get_json()

    #  allow partial JSON safely
    if not data:
        return jsonify({"error": "Request must be JSON"}), 400

    book["title"] = data.get("title", book["title"])
    book["author"] = data.get("author", book["author"])

    return jsonify({
        "message": "Book updated",
        "book": book
    }), 200


# DELETE
@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    global books

    book = next((b for b in books if b["id"] == id), None)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    books = [b for b in books if b["id"] != id]

    return jsonify({
        "message": "Book deleted"
    }), 200


# HOME ROUTE 
@app.route('/')
def home():
    return jsonify({
        "message": "Flask CRUD API is running",
        "endpoints": ["/books"]
    })


if __name__ == "__main__":
    app.run(debug=True)