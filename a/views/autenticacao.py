from django.shortcuts import render, get_object_or_404, redirect
from a.forms.usuario_form import UsuarioForm, UserForm
from a.forms.login_form import LoginForm
from django.contrib.auth import authenticate, login, logout
from rolepermissions.roles import assign_role
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from a.models.usuario import Usuario
from a.forms.usuario_update import UsuarioUpdateForm, UserUpdateForm
from django.contrib.auth.forms import UserCreationForm
from rolepermissions.checkers import has_role

def user_create(request):
	if request.user.is_authenticated:
		user = get_object_or_404(User, pk=request.user.id)
		usuario = get_object_or_404(Usuario, pk=user.id)
		mensagem = 'Você já está autenticado, deseja fazer logout?'
		if request.user == user:
			context = {
				'usuario': usuario,
				'user': user,
				'mensagem':mensagem
			}
			return render(request, 'a/user_read.html', context)
		else:
			return redirect('index')
	else:
		if request.method == "POST":
			form = UserCreationForm(request.POST)
			form_usuario = UsuarioForm(request.POST)
			form_user = UserForm(request.POST)
			cpf = request.POST.get('cpf')
			last_name = request.POST.get('last_name')
			first_name = request.POST.get('first_name')
			email = request.POST.get('email')
			if form.is_valid():
				if cpf.isdigit() and len(cpf)==11:
					try:
						usuario_cpf = Usuario.objects.get(cpf=cpf)
						usuario_email = User.objects.get(email=email)
						mensagem = 'Erro! Já existe um usuário com o mesmo cpf ou email'

						context = {
							'form': form,
							'form_usuario':form_usuario,
							'mensagem': mensagem,
							'form_user':form_user,
						}
						if usuario_cpf or usuario_email:
							return render(request, 'a/user_create.html', context)

					except Usuario.DoesNotExist:
						user = form.save()
						user.last_name = last_name
						user.save()
						user.first_name = first_name
						user.save()
						user.email = email
						user.save()
						usuario = Usuario(user = user, cpf = cpf)
						usuario.save()
						assign_role(user, 'usuario')
						return redirect('a:user_login')
				else:
					mensagem = 'O CPF é composto apenas 11 números, nada mais, nada menos'
					context = {
						'form': form,
						'form_usuario': form_usuario,
						'mensagem': mensagem,
						'form_user': form_user
					}
					return render(request, 'a/user_create.html', context)

			else:
				mensagem = 'Preencha os dados corretamente'
				context = {
					'form': form,
					'form_usuario': form_usuario,
					'mensagem': mensagem,
					'form_user':form_user
				}
				return render(request, 'a/user_create.html', context)

		else:
			form = UserCreationForm()
			form_usuario = UsuarioForm()
			form_user = UserForm()
			context={'form': form, 'form_usuario':form_usuario, 'form_user':form_user}
			return render(request, 'a/user_create.html', context)


def user_login(request):
	if request.user.is_authenticated:
		user = get_object_or_404(User, pk=request.user.id)
		usuario = get_object_or_404(Usuario, pk=user.id)
		mensagem = 'Você já está autenticado, deseja fazer logout?'
		if request.user == user:
			context = {
				'usuario': usuario,
				'user': user,
				'mensagem': mensagem
			}
			return render(request, 'a/user_read.html', context)
		else:
			return redirect('index')
	else:
		form = LoginForm()
		if request.method == 'GET':
			context = {
				'form':form
			}
			return render(request, 'a/user_login.html', context)

		else:
			username = request.POST.get('username')
			senha = request.POST.get('senha')
			user = authenticate(username = username, password = senha)

			if user:
				login(request, user)
				return redirect('index')
			else:
				mensagem = 'Usuário ou senha inválidos'
				context = {
					'form':form,
					'mensagem':mensagem
				}
				return render(request, 'a/user_login.html', context)


@login_required
def user_logout(request, user_id):
	user = get_object_or_404(User, pk = user_id)
	if request.user == user:
		logout(request)
	return redirect('index')

@login_required
def user_update(request,user_id):
	user= get_object_or_404(User, pk=user_id)
	usuario = get_object_or_404(Usuario, pk = user_id)
	if request.method == "POST":
		form = UserUpdateForm(request.POST, instance=user)
		form_usuario = UsuarioUpdateForm(request.POST, instance = usuario)
		cpf = request.POST.get('cpf')

		if form.is_valid():
			if cpf.isdigit() and len(cpf)==11:
				if cpf != usuario.cpf:
					try:
						usuario_cpf = Usuario.objects.get(cpf=cpf)
						mensagem = 'Erro! Já existe um usuário com o mesmo cpf'

						context = {
							'form': form,
							'form_usuario': form_usuario,
							'mensagem': mensagem,
						}
						if usuario_cpf:
							return render(request, 'a/user_update.html', context)

					except Usuario.DoesNotExist:
						user = form.save()
						usuario = form_usuario.save()
						return redirect('a:user_read', user_id)
				else:
					user = form.save()
					usuario = form_usuario.save()
					return redirect('a:user_read', user_id)
			else:
				mensagem = 'O CPF é composto apenas por 11 números'
				context = {
					'form': form,
					'form_usuario': form_usuario,
					'mensagem': mensagem,
				}
				return render(request, 'a/user_create.html', context)

		else:
			mensagem = 'Preencha os dados corretamente'
			context = {
				'form': form,
				'form_usuario': form_usuario,
				'mensagem': mensagem,
			}
			return render(request, 'a/user_update.html', context)

	else:
		form = UserUpdateForm(instance = user)
		form_usuario = UsuarioUpdateForm(instance = usuario)
		context = {'form': form, 'form_usuario': form_usuario}
		return render(request, 'a/user_update.html', context)