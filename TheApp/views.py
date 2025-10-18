from django.shortcuts import render
from .models import Guitarra, Categoria

def home(request):
    categorias = Categoria.objects.all()
    return render(request, 'main.html', {'categorias': categorias})


def categoria(request, categoria_id):
    categoria = Categoria.objects.get(id=categoria_id)
    guitarras = Guitarra.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    return render(request, 'categoria.html',{'categoria': categoria, 'guitarras':guitarras, 'categorias':categorias})


def detalle_guitarra(request,guitarra_id):
    guitarra = Guitarra.objects.get(id=guitarra_id)
    return render(request, 'detalle_guitarra.html',{'guitarra':guitarra})


def compra(request):
    return render(request, 'compra.html',{'compra':compra})