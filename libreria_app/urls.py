from django.urls import path
from . import views

app_name = 'libreria'

urlpatterns = [

    path('', views.get_book, name='home'),

    path('books/', views.list_books, name='list_books'),
    path('v2/', views.list_books_new, name='list_books_new'),
    path('new/', views.new_book, name='new_book'),
    path('<str:id>', views.details_book, name='details_book'),
    path('delete/<str:id>', views.delete_book, name='delete_book'),

]

    