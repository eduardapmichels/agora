from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User
from a.forms.texto_form import TextoForm
from a.models.texto import Texto
from a.models.comentario import Comentario
from a.models.avaliacao import Avaliacao
from rolepermissions.checkers import has_role


def texto_read(request, texto_id):
	texto = get_object_or_404(Texto, pk = texto_id)
	comentarios = Comentario.objects.filter(texto = texto)
	avaliacao = Avaliacao.objects.filter(texto = texto)
	if len(avaliacao)!=0:
		avaliacao = Avaliacao.objects.get(texto = texto)
	context = {
		'texto': texto,
		'comentarios': comentarios,
		'avaliacao':avaliacao,
	}
	return render(request, 'a/texto_read.html', context)


@has_role_decorator('autor')
def texto_update(request,user_id,texto_id):
	user = get_object_or_404(User, pk = user_id)
	texto = get_object_or_404(Texto, pk=texto_id)
	if request.user == user or has_role(request.user, ['professor']):
		if request.method == 'POST':
			form = TextoForm(request.POST, instance=texto)
			if form.is_valid():
				form.save()
				return redirect('a:texto_read', texto.id)

			else:
				context = {
					'form': form,
					'mensagem': 'Preencha os dados corretamente',
					'user':user,
					'texto':texto,
				}
				return render(request, 'a/texto_update.html', context)

		else:
			form = TextoForm(instance=texto)
			context = {
				'form': form,
				'user':user,
				'texto':texto
			}
			return render(request, 'a/texto_update.html', context)
	else:
		return redirect('index')


@has_role_decorator('autor')
def texto_create(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user:
		if request.method == 'POST':
			form = TextoForm(request.POST)
			if form.is_valid():
				texto = form.save()
				texto.user = user
				texto.save()
				return redirect('a:texto_read', texto.id)

			else:
				context = {
					'user': user,
					'form': form,
					'mensagem': 'Preencha os dados corretamente',
				}
				return render(request, 'a/texto_create.html', context)

		else:
			form = TextoForm()
			context = {
				'form':form,
			}
			return render(request,'a/texto_create.html', context)
	else:
		return redirect('index')

@has_role_decorator('autor')
def texto_delete(request,user_id,texto_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user or has_role(request.user, ['professor']):
		texto = get_object_or_404(Texto, pk = texto_id)
		texto.delete()
		return redirect('a:textos_proprios', user.id)
	else:
		return redirect('index')


@has_role_decorator('autor')
def texto_pub(request,user_id,texto_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user or has_role(request.user, ['professor']):
		texto = get_object_or_404(Texto, pk=texto_id)
		if texto.publico==True:
			texto.publico=False
			texto.save()
		else:
			texto.publico=True
			texto.save()
		return redirect('a:texto_read', texto_id)
	else:
		return redirect('index')


@has_role_decorator('autor')
def textos_proprios(request,user_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user:
		textos = Texto.objects.filter(user = user)
		context = {
			'textos': textos,
			'user': user,
		}
		return render(request, 'a/texto_proprio.html', context)
	else:
		return redirect('index')

