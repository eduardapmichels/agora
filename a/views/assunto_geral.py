from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required #se colocar em cima da função  com um @loginrequired transforma em uma view só quando estiver logado
from rolepermissions.decorators import has_role_decorator, has_permission_decorator #ve se é um usuário e se tem X função
from django.contrib.auth.models import User
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica
from a.forms.assuntogeral_form import AssuntoGeralForm


def assuntos_pasta_list(request):
	assuntos = AssuntoGeral.objects.all()
	pastas = PastaTematica.objects.all()
	# quantidade de trabalhos em uma pasta tematica
	context = {
		'assuntos': assuntos,
		'pastas': pastas,
	}
	return render(request, 'a/assuntos_pasta_list.html', context)

def assunto_geral_delete(request,assunto_id):
	assuntos= get_object_or_404(AssuntoGeral, pk = assunto_id)
	assuntos.delete()
	context={

	}
	return render(request, 'a/assuntos_pasta_list.html', context)



def assuntogeral_create(request):
	mensagem= False
	if request.method == 'POST':
		form=AssuntoGeralForm(request.POST)
		if form.is_valid():
			form.save()
			mensagem="Assunto Geral criado com sucesso!"
			return redirect('a:assuntos_pasta_list')
		else:
			context= {
				'form': form,
				'mensagem':mensagem,
			}
			return render (request, 'a/assuntogeral_create.html', context)

	else:
		form = AssuntoGeralForm()
		context = {
			'form':form,
		}
		return render(request, 'a/assuntogeral_create.html', context)