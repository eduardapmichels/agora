from a.filters import TextoFilter
from django.shortcuts import render, get_object_or_404, redirect
from a.models.texto import Texto
from rolepermissions.checkers import has_role
def texto_filter(request):
    textos = Texto.objects.filter(publico=True).order_by('titulo')
    filtro = TextoFilter(request.GET, queryset = textos)
    textos = filtro.qs
    context = {
        'textos':textos,
        'filter':filtro
    }
    return render(request, 'a/texto_filter.html', context)

