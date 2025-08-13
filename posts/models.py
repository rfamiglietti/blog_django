# posts/models.py

from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='posts_images/') # Novo campo de imagem
    author = models.CharField(max_length=100, default='Anônimo')
    category = models.CharField(max_length=100, default='Geral')

    def __str__(self):
        return self.title