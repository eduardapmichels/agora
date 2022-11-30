from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica
from a.models.texto import Texto
from a.models.comentario import  Comentario

def index(request):
	assuntos = list(User.objects.all())
	len_assuntos = len(assuntos)
	if len_assuntos<5:
		assuntos = assuntos
	else:
		assuntos = assuntos[:5]

	context = {
		'assuntos' : assuntos
	}
	return render(request, 'content.html', context)

def assuntos_pasta_list(request):
	assuntos = AssuntoGeral.objects.all()
	pastas = PastaTematica.objects.all()
	# quantidade de trabalhos em uma pasta tematica
	context = {
		'assuntos': assuntos,
		'pastas': pastas,
	}
	return render(request, 'assuntos_pasta_list.html', context)

def pasta_texto_list(request, pasta_id):
	pasta = get_object_or_404(PastaTematica, pk = pasta_id)
	textos = Texto.objects.filter(pasta_tematica = pasta).filter(publico = True)
	# quantidade de trabalhos em uma pasta tematica
	context = {
		'textos': textos,
		'pasta': pasta,
	}
	return render(request, 'pasta_texto_list.html', context)

def texto_read(request, pasta_id, texto_id):
	texto = get_object_or_404(Texto, pk = texto_id)
	comentarios = Comentario.objects.filter(descricao = texto)
	context = {
		'texto': texto,
		'comentarios': comentarios
	}
	return render(request, 'texto_read.html', context)
