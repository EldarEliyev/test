from django.test import TestCase
from .models import Book 

class BookModelTest(TestCase):
    def setUp(self):
        Book.objects.create(title="Cirtdan",  price=50, has_stock=True, author="Eldarovic")

    def test_book_created(self):
        book = Book.objects.get(title="Cirtdan")
        self.assertEqual(book.price, 50)
        self.assertTrue(book.has_stock)
        self.assertEqual(book.author, "Eldarovic")
