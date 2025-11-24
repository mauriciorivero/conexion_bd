from .database import Database
from .Libro import Libro

class LibroService:
    def __init__(self):
        self.db = Database()

    def get_all_libros(self):
        connection = self.db.get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Libro")
        results = cursor.fetchall()
        libros = []
        for row in results:
            libro = Libro(
                row['title'],
                row['isbn'],
                row['author'],
                row['publicationYear'],
                row['totalNumPages'],
                row['isAvailable']
            )
            libros.append(libro)
        cursor.close()
        return libros

    def insert_libro(self, libro):
        connection = self.db.get_connection()
        cursor = connection.cursor()
        query = "INSERT INTO Libro (title, isbn, author, publicationYear, totalNumPages, isAvailable) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (libro.title, libro.isbn, libro.author, libro.publication_year, libro.total_num_pages, libro.is_available)
        cursor.execute(query, values)
        connection.commit()
        cursor.close()
        return True
