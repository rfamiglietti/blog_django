# posts/views.py
from django.shortcuts import render
from .models import Post  # Importe o modelo Post

def home(request):
    posts = Post.objects.all()  # Busca todas as postagens do banco de dados
    context = {
        'posts': posts  # Passa as postagens para o contexto
    }
    return render(request, 'posts/home.html', context)