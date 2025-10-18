from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_autores, name='listar_autores'),
    path('<int:id>/', views.ver_autor, name='ver_autor'), # Opcional, para ver detalles de un autor
    path('agregar/', views.agregar_autor, name='agregar_autor'),
    path('editar/<int:id>/', views.editar_autor, name='editar_autor'),
    path('borrar/<int:id>/', views.borrar_autor, name='borrar_autor'),
]