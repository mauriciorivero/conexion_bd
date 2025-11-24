from flask import Flask, jsonify, request
from .LibroService import LibroService
from .Libro import Libro

app = Flask(__name__)
libro_service = LibroService()

@app.route('/libros', methods=['GET'])
def get_libros():
    libros = libro_service.get_all_libros()
    # Convert list of objects to list of dicts
    libros_dict = [
        {
            'title': l.title,
            'isbn': l.isbn,
            'author': l.author,
            'publicationYear': l.publication_year,
            'totalNumPages': l.total_num_pages,
            'isAvailable': l.is_available
        }
        for l in libros
    ]
    return jsonify(libros_dict)

@app.route('/libros', methods=['POST'])
def create_libro():
    data = request.get_json()
    new_libro = Libro(
        data['title'],
        data['isbn'],
        data['author'],
        data['publicationYear'],
        data['totalNumPages'],
        True # Default to available
    )
    libro_service.insert_libro(new_libro)
    return jsonify({'message': 'Libro created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=True)
