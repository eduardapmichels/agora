from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from a.models.usuario import Usuario
from rolepermissions.decorators import has_role_decorator, has_permission_decorator, has_role
from rolepermissions.roles import assign_role, remove_role
from django.contrib.auth.models import User
from a.forms.change_role_pass import ChangeRolePassForm
from a.forms.usuario_role import UsuarioRoleForm
from rolepermissions.checkers import has_role

@login_required
def user_read(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user:
		try:
			usuario = Usuario.objects.get(user = user)

		except Usuario.DoesNotExist:
			if user.is_superuser:
				assign_role(user, 'usuario')
				assign_role(user, 'autor')
				assign_role(user, 'professor')
				usuario = Usuario(user=user)
				usuario.save()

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
	usuario = get_object_or_404(Usuario, pk = user_id)
	user.delete()
	usuario.delete()
	return redirect('index')

@has_role_decorator('professor')
def user_update_prof(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	usuario = get_object_or_404(User, pk = user_id)
	if request.method == 'POST':
		form = UsuarioRoleForm(request.POST)
		role = request.POST.get('role')
		if form.is_valid():
			if role == 'professor':
				assign_role(user, 'usuario')
				assign_role(user, 'autor')
				assign_role(user, 'professor')
			if role == 'autor':
				assign_role(user, 'usuario')
				assign_role(user, 'autor')
				if has_role(user, ['professor']):
					remove_role(user, 'professor')
			if role == 'usuario':
				assign_role(user, 'usuario')
				if has_role(user, ['autor']):
					remove_role(user, 'autor')

				if has_role(user, ['professor']):
					remove_role(user, 'professor')
			return redirect('index')

		else:
			context = {
				'user':user,
				'form': form,
				'mensagem': 'Preencha corretamente os dados',
				'usuario':usuario
			}
			return render(request, 'a/user_update_prof.html', context)

	else:
		form = UsuarioRoleForm()
		context = {
			'user':user,
			'form': form,
			'usuario':usuario
		}
		return render(request, 'a/user_update_prof.html', context)

@login_required
def user_delete(request, user_id):
	user = get_object_or_404(User, pk=user_id)
	usuario = get_object_or_404(Usuario, pk= user_id)
	if request.user == user:
		user.delete()
		usuario.delete()
		return redirect('index')
	else:
		return redirect('index')

@has_role_decorator('usuario')
def change_autor(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	usuario = get_object_or_404(Usuario, pk = user_id)
	if request.user == user:
		form = ChangeRolePassForm()
		mensagem = False
		if request.method == 'GET':
			context = {
				'form':form,
				'user':user,
				'mensagem':mensagem,
				'usuario':usuario
			}
			return render(request, 'a/change_role_pass.html', context)

		else:
			senha = request.POST.get('senha')
			senha_autor = 'autoresfilosofais'
			if senha == senha_autor:
				context = {
					'user':user,
					'usuario':usuario
				}
				assign_role(user, 'autor')
				return render(request, 'a/user_read.html', context)
			else:
				mensagem = 'Senha inválida'
				context = {
					'form':form,
					'user':user,
					'mensagem':mensagem,
					'usuario':usuario
				}
				return render(request, 'a/change_role_pass.html', context)
	else:
		return redirect('index')
@has_role_decorator('autor')
def change_professor(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	usuario = get_object_or_404(Usuario, pk = user_id)
	if request.user == user:
		form = ChangeRolePassForm()
		mensagem = False
		if request.method == 'GET':
			context = {
				'form':form,
				'user':user,
				'mensagem':mensagem,
				'usuario':usuario
			}
			return render(request, 'a/change_role_pass.html', context)

		else:
			senha = request.POST.get('senha')
			senha_prof = 'profilosofando'
			if senha == senha_prof:
				context = {
					'user':user,
					'usuario':usuario,
				}
				assign_role(user, 'professor')
				return render(request, 'a/user_read.html', context)
			else:
				mensagem = 'Senha inválida'
				context = {
					'form':form,
					'usuario':usuario,
					'mensagem':mensagem,
					'user':user
				}
				return render(request, 'a/change_role_pass.html', context)
	else:
		return redirect('index')