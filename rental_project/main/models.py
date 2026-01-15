from django.db import models

class Game(models.Model):
    KATEGORI_CHOICES = [
        ('PS5', 'PlayStation 5'),
        ('Switch', 'Nintendo Switch'),
    ]

    judul = models.CharField(max_length=200)
    gambar = models.ImageField(upload_to='games/', blank=True, null=True)
    kategori = models.CharField(max_length=10, choices=KATEGORI_CHOICES)
    
    def __str__(self):
        return self.judul