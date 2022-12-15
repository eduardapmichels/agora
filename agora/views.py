from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral

def index(request):
	assuntos = list(AssuntoGeral.objects.all())
	len_assuntos = len(assuntos)
	if len_assuntos<5:
		assuntos = assuntos
	else:
		assuntos = assuntos[:5]

	context = {
		'assuntos':assuntos
	}
	return render(request, 'content.html', context)

def sobre(request):
	return render(request, 'sobre.html')