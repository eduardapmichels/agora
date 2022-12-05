from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required #se colocar em cima da função  com um @loginrequired transforma em uma view só quando estiver logado
from rolepermissions.decorators import has_role_decorator, has_permission_decorator #ve se é um usuário e se tem X função
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica


def assuntos_pasta_list(request):
	assuntos = AssuntoGeral.objects.all()
	pastas = PastaTematica.objects.all()
	# quantidade de trabalhos em uma pasta tematica
	context = {
		'assuntos': assuntos,
		'pastas': pastas,
	}
	return render(request, 'a/assuntos_pasta_list.html', context)
