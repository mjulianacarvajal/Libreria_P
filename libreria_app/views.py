from django.shortcuts import render, redirect
from django.contrib import messages
from rest_framework.response import Response
from rest_framework.decorators import api_view
#from django.contrib.auth.decorators import login_required

"""from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status   
"""

from libreria_app.models import LibraryItem


@api_view(['GET'])
def get_book(request):
    return render(request, 'home.html')

# Create your views here.
"""
@api_view(['GET'])
def get_book(request):
    return render(request, 'home.html')

@api_view(['POST'])
def get_book(request):
    return render(request, 'home.html')
"""
    
def list_books(request): 
    libros = LibraryItem.objects.all(avaible=True).order_by('-added_on')

    context = {
        'libros': libros,
      # 'titulo_pagina': 'Catálogo de Libros'
    }
    return render(request, "listBook.html", context)


def list_books_new(request):
    libros = LibraryItem.objects.all(avaible=True).order_by('-added_on')
    context = {
            'libros': libros,
        # 'titulo_pagina': 'Catálogo de Libros'
        }

    return Response({"message": "Lista de libros v2"}, status=200)

def details_book(request, id: str):
    try:
        libro = LibraryItem.objects.get(id=id)
        context = {
            'libro': libro,
            # 'titulo_pagina': f'Detalle de {libro.title}'
        }
        return render(request, "detailsBook.html", context)
    except LibraryItem.DoesNotExist:
        return Response({"error": "Libro no encontrado"}, status=404)
    


"""Vista para crear un nuevo libro en MongoDB (con autenticación)"""
#@login_required
def new_book(request):
    print(f"Method: {request.method}")
    if request.method == 'POST':
        # Lógica para procesar el formulario y guardar el nuevo libro
        title = request.POST.get('title')
        author = request.POST.get('author')
        year = request.POST.get('year')
        genre = request.POST.get('genre')
        isbn = request.POST.get('isbn')
        

        nuevo_libro = LibraryItem(
            title=title,
            author=author,
            year=int(year),
            genre=genre,
            isbn=isbn,
            username=request.user
        )
        nuevo_libro.save()

        message = f"Libro '{title}' creado exitosamente."

        return redirect('libreria:list_books')
    
    return render(request, 'newBook.html')  


def delete_book(request, id: str):
    try:
        libro = LibraryItem.objects.get(id=id)
        libro.delete()
        messages.success(request, f"Libro '{libro.title}' eliminado exitosamente.")
        return redirect('libreria:list_books')
    except LibraryItem.DoesNotExist:
        messages.error(request, "Libro no encontrado.")
        return redirect('libreria:list_books')
    except LibraryItem.DoesNotExist:
        return Response({"error": "Libro no encontrado"}, status=404)