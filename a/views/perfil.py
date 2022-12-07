from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from a.models.usuario import Usuario
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from rolepermissions.roles import assign_role
from django.contrib.auth.models import User
from a.forms.change_role_pass import ChangeRolePassForm

@login_required
def user_read(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	usuario = get_object_or_404(Usuario, pk = user_id)
	if request.user == user:
		context = {
			'usuario': usuario,
			'user':user
		}
		return render(request, 'a/user_read.html', context)
	else:
		return redirect('index')

@has_role_decorator('professor')
def user_list(request):
	usuarios = User.objects.all()
	context = {
		'usuarios':usuarios,
	}
	return render(request, 'a/user_list.html', context)


@has_role_decorator('professor')
def user_delete_prof(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	user.delete()
	return redirect('a:user_list')

@has_role_decorator('usuario')
def user_delete(request, user_id):
	user = get_object_or_404(User, pk=user_id)
	if request.user == user:
		user.delete()
		return redirect('index')
	else:
		return redirect('index')

@has_role_decorator('usuario')
def change_autor(request, user_id):
	usuario = get_object_or_404(User, pk = user_id)
	if request.user == usuario:
		form = ChangeRolePassForm()
		mensagem = False
		if request.method == 'GET':
			context = {
				'form':form,
				'usuario':usuario,
				'mensagem':mensagem
			}
			return render(request, 'a/change_role_pass.html', context)

		else:
			senha = request.POST.get('senha')
			senha_autor = '@utor.ifrsAgOrA_pac.MAN_:)_SENHAMAGICA'
			if senha == senha_autor:
				context = {
					'usuario':usuario,
				}
				assign_role(usuario, 'autor')
				return render(request, 'a/user_read.html', context)
			else:
				mensagem = 'Senha inválida'
				context = {
					'form':form,
					'usuario':usuario,
					'mensagem':mensagem
				}
				return render(request, 'a/change_role_pass.html', context)
	else:
		return redirect('index')
@has_role_decorator('autor')
def change_professor(request, user_id):
	usuario = get_object_or_404(User, pk = user_id)
	if request.user == usuario:
		form = ChangeRolePassForm()
		mensagem = False
		if request.method == 'GET':
			context = {
				'form':form,
				'usuario':usuario,
				'mensagem':mensagem
			}
			return render(request, 'a/change_role_pass.html', context)

		else:
			senha = request.POST.get('senha')
			senha_prof = 'pr0F55OR.ifrsAgOrA_pac.MAN_:)_SENHAMAGICA'
			if senha == senha_prof:
				context = {
					'usuario':usuario,
				}
				assign_role(usuario, 'professor')
				return render(request, 'a/user_read.html', context)
			else:
				mensagem = 'Senha inválida'
				context = {
					'form':form,
					'usuario':usuario,
					'mensagem':mensagem
				}
				return render(request, 'a/change_role_pass.html', context)
	else:
		return redirect('index')