from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required #se colocar em cima da função  com um @loginrequired transforma em uma view só quando estiver logado
from rolepermissions.decorators import has_role_decorator, has_permission_decorator #ve se é um usuário e se tem X função
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica
from a.models.texto import Texto
from a.forms.pasta_tematica_form import PastaTematicaForm
from a.models.avaliacao import Avaliacao


def pasta_texto_list(request, pasta_id):
	pasta = get_object_or_404(PastaTematica, pk = pasta_id)
	textos = Texto.objects.filter(pasta_tematica = pasta).filter(publico = True)
	avaliacao = Avaliacao.objects.all()
	# quantidade de trabalhos em uma pasta tematica
	context = {
		'textos': textos,
		'pasta': pasta,
		'avaliacao':avaliacao,
	}
	return render(request, 'a/pasta_texto_list.html', context)

def pasta_tematica_delete(request, pasta_tematica_id):
	pasta = get_object_or_404(PastaTematica, pk=pasta_tematica_id)
	pasta.delete()
	return redirect('a:assuntos_pasta_list')

def pasta_tematica_create(request):
	mensagem = False
	if request.method == 'POST':
		form = PastaTematicaForm(request.POST)
		if form.is_valid():
			form.save()
			mensagem = "Pasta temática criada com sucesso!"
			return redirect('a:assuntos_pasta_list')
		else:
			context = {
				'form': form,
				'mensagem': mensagem,
			}
			return render(request, 'a/pasta_tematica_create.html', context)

	else:
		form = PastaTematicaForm()
		context = {
			'form': form,
		}
		return render(request, 'a/pasta_tematica_create.html', context)

def pasta_tematica_update(request, pasta_tematica_id):
	mensagem = False
	pasta = get_object_or_404(PastaTematica, pk = pasta_tematica_id)
	if request.method == 'POST':
		form = PastaTematicaForm(request.POST, instance = pasta)
		if form.is_valid():
			form.save()
			return redirect('a:pasta_texto_list', pasta_tematica_id)
		else:
			context = {
				'form': form,
				'mensagem': mensagem,
				'pasta':pasta
			}
			return render(request, 'a/pasta_tematica_update.html', context)

	else:
		form = PastaTematicaForm(instance = pasta)
		context = {
			'form': form,
			'pasta':pasta
		}
		return render(request, 'a/pasta_tematica_update.html', context)

