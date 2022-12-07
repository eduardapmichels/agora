from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User
from a.models.comentario import Texto
from a.models.comentario import Comentario


@login_required
@has_role_decorator('autor')
def comentario_create(request, user_id, texto.id):
    user = get_object_or_404(User, pk = user_id)
    if request.method == 'POST':
        form = Comentario(request.POST)
        if form.is_valid():
            comentario = form.save()
        return redirect('a:texto_read', texto.id)

        else:
            context = {
                'user': user,
				'form': form,
				'mensagem': 'Preencha os dados corretamente',
			}
            return render(request, 'a/comentario_create.html', context)

	else:
		form = TextoForm()
		context = {
			'form':form,
		}
		return render(request,'a/comentario_create.html', context)

@login_required
@has_role_decorator('autor')
def comentario_delete(request,user_id,comentario_id):
	comentario = get_object_or_404(Texto, pk = comentario_id)
	pasta = comentario.pasta_tematica
	comentario.delete()
	return redirect('a:texto_read', user_id)
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User
from a.models.comentario import Texto
from a.models.comentario import Comentario


@login_required
@has_role_decorator('autor')
def comentario_create(request, user_id, texto.id):
    user = get_object_or_404(User, pk = user_id)
    if request.method == 'POST':
        form = Comentario(request.POST)
        if form.is_valid():
            comentario = form.save()
        return redirect('a:texto_read', texto.id)

        else:
            context = {
                'user': user,
				'form': form,
				'mensagem': 'Preencha os dados corretamente',
			}
            return render(request, 'a/comentario_create.html', context)

	else:
		form = TextoForm()
		context = {
			'form':form,
		}
		return render(request,'a/comentario_create.html', context)

@login_required
@has_role_decorator('autor')
def comentario_delete(request,user_id,comentario_id):
	comentario = get_object_or_404(Texto, pk = comentario_id)
	pasta = comentario.pasta_tematica
	comentario.delete()
	return redirect('a:texto_read', user_id)