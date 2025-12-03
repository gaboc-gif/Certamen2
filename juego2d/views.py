from django.shortcuts import render

def juego_canvas(request):
    # Busca el archivo HTML en la carpeta templates/juego2d
    return render(request, "juego2d/canvas.html")