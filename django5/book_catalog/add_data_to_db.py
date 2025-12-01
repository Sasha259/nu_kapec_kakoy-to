import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'book_catalog.settings')

django.setup()

from books.models import Author, Book, BookDetail

Author.objects.all().delete()
Book.objects.all().delete()
BookDetail.objects.all().delete()

authors = [
    Author(id=1, name='лев толстой', img_src='', years_of_age='1828-1910',
           bio='Русский писатель, философ, публицист, родоначальник толстовства.',
works='Война и мир, Анна Каренина'),
    Author(id=2, name='фёдор достоевский', img_src='', years_of_age='1821-1881',
           bio='Один из величайших русских писателей, мыслитель, философ.',
works='Преступление и наказание, Идиот'),
    Author(id=3, name='александр пушкин', img_src='', years_of_age='1799-1837',
           bio='Русский поэт, драматург, основоположник современного русского языка.',
works='Евгений Онегин, Борис Годунов')
]

Author.objects.bulk_create(authors)

books = [
    Book(id=1, author_id=1, name='война и мир', year_of_manufacture='1869-01-01', description='Эпическое произведение о войне 1812 года.'),
    Book(id=2, author_id=2, name='преступление и наказание', year_of_manufacture='1866-01-01', description='Рассказ о преступлении и его моральных последствиях.'),
    Book(id=3, author_id=3, name='евгений онегин', year_of_manufacture='1833-01-01', description='Роман в стихах о дворянском обществе.')
]
Book.objects.bulk_create(books)

book_details = [
    BookDetail(id=1, city='Ясная поляна', img_src=''),
    BookDetail(id=2, city='Санкт-Петербург', img_src=''),
    BookDetail(id=3, city='Кишинёв', img_src='')
]

BookDetail.objects.bulk_create(book_details)

print('База данных успешно сделана!')

