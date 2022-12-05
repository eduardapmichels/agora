from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User
from a.forms.texto_form import TextoForm
from a.models.texto import Texto
from a.models.comentario import  Comentario


def texto_read(request, pasta_id, texto_id):
	texto = get_object_or_404(Texto, pk = texto_id)
	comentarios = Comentario.objects.filter(descricao = texto)
	context = {
		'texto': texto,
		'comentarios': comentarios
	}
	return render(request, 'texto_read.html', context)

def texto_update(request, texto_id):
	#texto = get_object_or_404
	pass

def texto_create(request):

	if request.method == 'POST':
		form = TextoForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('texto_read', form.id)

		else:
			context = {
				'form': form,
				'mensagem': 'Preencha os dados corretamente',
			}
			return render(request, 'texto_create.html', context)

	else:
		form = TextoForm()
		context = {
			'form':form,
		}
		return render(request,'texto_create.html', context)

def texto_delete(request, texto_id):
	texto = get_object_or_404(Texto, pk = texto_id)
	pasta = texto.pasta_tematica
	texto.delete()
	return redirect('pasta_texto_list', pasta.id)

def texto_pub(request, texto_id):
	#texto = get_object_or_404(Texto, pk = texto_id)
	#if texto.texto
	pass