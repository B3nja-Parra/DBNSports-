from django.shortcuts import render

def home(request):
    return render(request,"core/home.html")

def contacto(request):
    return render(request,"core/contacto.html")

def productos(request):
    return render(request,"core/productos.html")

def quienessomos(request):
    return render(request,"core/quienessomos.html")