from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required #se colocar em cima da função  com um @loginrequired transforma em uma view só quando estiver logado
from rolepermissions.decorators import has_role_decorator, has_permission_decorator #ve se é um usuário e se tem X função
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica
from a.models.texto import Texto


def pasta_texto_list(request, pasta_id):
	pasta = get_object_or_404(PastaTematica, pk = pasta_id)
	textos = Texto.objects.filter(pasta_tematica = pasta).filter(publico = True)
	# quantidade de trabalhos em uma pasta tematica
	context = {
		'textos': textos,
		'pasta': pasta,
	}
	return render(request, 'a/pasta_texto_list.html', context)

