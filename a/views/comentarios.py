from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User
from a.models.texto import Texto
from a.models.comentario import Comentario
from a.forms.comentario_form import ComentarioForm
from rolepermissions.checkers import has_role


@login_required
def comentario_create(request, texto_id, user_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user:
		texto = get_object_or_404(Texto, pk = texto_id)
		if request.method == 'POST':
			form = ComentarioForm(request.POST)
			descricao = request.POST.get('descricao')
			if form.is_valid():
				comentario = Comentario(user=user, texto=texto, descricao=descricao)
				comentario.save()
				return redirect('a:texto_read', texto.id)

			else:
				context = {
					'user':user,
					'texto': texto,
					'form_comentario': form
				}
				return render(request, 'a/comentario_create.html', context)

		else:
			form = ComentarioForm()
			context = {
				'user':user,
				'texto': texto,
				'form_comentario': form
			}
			return render(request,'a/comentario_create.html', context)
	else:
		return redirect('index')


@login_required
def comentario_delete(request,texto_id, user_id,comentario_id):
	user = get_object_or_404(User, pk = user_id)
	texto = get_object_or_404(Texto, pk = texto_id)
	if request.user == user or request.user==texto.user:
		comentario = get_object_or_404(Comentario, pk = comentario_id)
		comentario.delete()
		return redirect('a:texto_read', texto_id)
	else:
		return redirect('index')