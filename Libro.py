class Libro:
    def __init__(self, title, isbn, author, year, num_pages, available):
        self._title = title
        self._isbn = isbn
        self._author = author
        self._publication_year = year
        self._total_num_pages = num_pages
        self._is_available = available

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, title):
        self._title = title

    @property
    def isbn(self):
        return self._isbn

    @isbn.setter
    def isbn(self, isbn):
        self._isbn = isbn

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, author):
        self._author = author

    @property
    def publication_year(self):
        return self._publication_year

    @publication_year.setter
    def publication_year(self, year):
        self._publication_year = year

    @property
    def total_num_pages(self):
        return self._total_num_pages

    @total_num_pages.setter
    def total_num_pages(self, num_pages):
        self._total_num_pages = num_pages

    @property
    def is_available(self):
        return self._is_available

    @is_available.setter
    def is_available(self, available):
        self._is_available = available

    def loan(self):
        self._is_available = False

    def return_book(self):
        self._is_available = True
