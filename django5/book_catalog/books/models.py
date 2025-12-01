from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    img_src = models.URLField(blank=True, null=True)
    years_of_age = models.CharField(max_length=50)
    bio = models.TextField()
    works = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'author'
        ordering = ['name']

    def __str__(self):
        return self.name

class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    name = models.CharField(max_length=255)
    year_of_manufacture = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'book'
        ordering = ['name']

    def __str__(self):
        return self.name

class BookDetail(models.Model):
    city = models.CharField(max_length=255)
    img_src = models.URLField(blank=True, null=True)
    class Meta:
        db_table = 'bookdetail'
        ordering = ['city']
    def __str__(self):
        return self.city
    

