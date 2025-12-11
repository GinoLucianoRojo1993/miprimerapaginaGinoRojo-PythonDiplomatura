from django.shortcuts import render, redirect
from .models import Post
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm


def home(request):
    posts = Post.objects.order_by('-fecha_publicacion')[:5]
    return render(request, 'home.html', {'posts': posts})


def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AutorForm()
    return render(request, 'autor_form.html', {'form': form})


def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoriaForm()
    return render(request, 'categoria_form.html', {'form': form})


def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'post_form.html', {'form': form})


def buscar_post(request):
    resultados = None
    termino = ''

    if request.method == 'POST':
        form = BuscarPostForm(request.POST)
        if form.is_valid():
            termino = form.cleaned_data['termino']
            resultados = Post.objects.filter(titulo__icontains=termino)
    else:
        form = BuscarPostForm()

    contexto = {
        'form': form,
        'resultados': resultados,
        'termino': termino,
    }
    return render(request, 'buscar_post.html', contexto)
