from django.http import HttpResponse
from datetime import datetime
from django.http import JsonResponse
import json
from django.db import connection

def saludar(request):
    return HttpResponse("Hola, mi primer proyecto Django :D")

def bienvenida(request):
    return HttpResponse("Bienvenida a mi primer proyecto Django")

def calcular_edad(request):
    anio_nacimiento = request.GET.get('anio_nacimiento')
    edad= datetime.now().year - int(anio_nacimiento)
    return JsonResponse({"edad": edad})

def insertar_producto (request):
    if request.method == "POST":
        data = json.loads(request.body)
        nombre = data.get("Nombre")
        precio = data.get("Precio")

        respuesta = {
            "nombre": nombre,
            "precio": precio,
        }
    return JsonResponse(respuesta)

def listar_personas(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM usuario")
        usuario = cursor.fetchall()
    
    return JsonResponse({"usuario": usuario})
