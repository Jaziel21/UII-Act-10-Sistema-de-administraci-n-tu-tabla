from django.shortcuts import render, redirect, get_object_or_404
from .models import Autor
from datetime import datetime # Importar para manejar fechas

# Listar todos los autores
def listar_autores(request):
    autores = Autor.objects.all().order_by('apellido', 'nombre') # Ordenar por apellido y luego nombre
    return render(request, 'listar_autores.html', {'autores': autores})

# Ver detalles de un autor
def ver_autor(request, id):
    autor = get_object_or_404(Autor, id=id)
    return render(request, 'ver_autor.html', {'autor': autor})

# Agregar un nuevo autor
def agregar_autor(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        nacionalidad = request.POST.get('nacionalidad') # Usar .get() para campos opcionales
        fecha_nacimiento_str = request.POST.get('fecha_nacimiento')
        bibliografia = request.POST.get('bibliografia')
        pagina_web = request.POST.get('pagina_web')

        fecha_nacimiento = None
        if fecha_nacimiento_str:
            fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()

        Autor.objects.create(
            nombre=nombre,
            apellido=apellido,
            nacionalidad=nacionalidad,
            fecha_nacimiento=fecha_nacimiento,
            bibliografia=bibliografia,
            pagina_web=pagina_web
        )
        return redirect('listar_autores')
    return render(request, 'agregar_autor.html')

# Editar un autor existente
def editar_autor(request, id):
    autor = get_object_or_404(Autor, id=id)
    if request.method == 'POST':
        autor.nombre = request.POST['nombre']
        autor.apellido = request.POST['apellido']
        autor.nacionalidad = request.POST.get('nacionalidad')
        fecha_nacimiento_str = request.POST.get('fecha_nacimiento')
        autor.bibliografia = request.POST.get('bibliografia')
        autor.pagina_web = request.POST.get('pagina_web')

        if fecha_nacimiento_str:
            autor.fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
        else:
            autor.fecha_nacimiento = None # Asegurarse de que se guarda como None si el campo está vacío

        autor.save()
        return redirect('listar_autores')
    return render(request, 'editar_autor.html', {'autor': autor})

# Borrar un autor
def borrar_autor(request, id):
    autor = get_object_or_404(Autor, id=id)
    if request.method == 'POST':
        autor.delete()
        return redirect('listar_autores')
    return render(request, 'borrar_autor.html', {'autor': autor})