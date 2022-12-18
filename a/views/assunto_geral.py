from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required #se colocar em cima da função  com um @loginrequired transforma em uma view só quando estiver logado
from rolepermissions.decorators import has_role_decorator, has_permission_decorator #ve se é um usuário e se tem X função
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica
from a.forms.assuntogeral_form import AssuntoGeralForm
from a.models.texto import Texto
from rolepermissions.checkers import has_role

def assuntos_pasta_list(request):
	assuntos = AssuntoGeral.objects.all()
	pastas = PastaTematica.objects.all()
	textos = Texto.objects.all()
	context = {
		'assuntos': assuntos,
		'pastas': pastas,
		'textos':textos,
	}
	return render(request, 'a/assuntos_pasta_list.html', context)

@has_role_decorator('professor')
def assuntogeral_delete(request,assunto_geral_id):
	assuntos= get_object_or_404(AssuntoGeral, pk = assunto_geral_id)
	assuntos.delete()
	return redirect('a:assuntos_pasta_list')


@has_role_decorator('professor')
def assuntogeral_create(request):
	mensagem= False
	if request.method == 'POST':
		form=AssuntoGeralForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('a:assuntos_pasta_list')
		else:
			mensagem = 'Preencha os dados corretamente'
			context= {
				'form': form,
				'mensagem':mensagem,
			}
			return render(request, 'a/assuntogeral_create.html', context)

	else:
		form = AssuntoGeralForm()
		context = {
			'form':form,
		}
		return render(request, 'a/assuntogeral_create.html', context)

@has_role_decorator('professor')
def assuntogeral_update(request, assunto_geral_id):
	assunto_geral = get_object_or_404(AssuntoGeral, pk=assunto_geral_id)
	if request.method == 'POST':
		form=AssuntoGeralForm(request.POST, instance = assunto_geral)
		if form.is_valid():
			form.save()
			return redirect('a:assuntos_pasta_list')
		else:
			mensagem = 'Preencha os dados corretamente'
			context= {
				'form': form,
				'mensagem':mensagem,
				'assunto_geral':assunto_geral
			}
			return render(request, 'a/assuntogeral_update.html', context)

	else:
		form = AssuntoGeralForm(instance = assunto_geral)
		context = {
			'form':form,
			'assunto_geral':assunto_geral
		}
		return render(request, 'a/assuntogeral_update.html', context)