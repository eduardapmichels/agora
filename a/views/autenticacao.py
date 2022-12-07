from django.shortcuts import render, get_object_or_404, redirect
from a.forms.usuario_form import UsuarioForm
from a.forms.login_form import LoginForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import decorators
from rolepermissions.roles import assign_role
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from a.models.usuario import Usuario

def user_create(request):
	if request.method == "POST":
		form = UsuarioForm(request.POST)

		username = request.POST.get('username')
		first_name = request.POST.get('first_name')
		last_name = request.POST.get('last_name')
		cpf = request.POST.get('cpf')
		email = request.POST.get('email')
		password = request.POST.get('password')
		password_confirma = request.POST.get('password_confirma')


		if form.is_valid():
			if password == password_confirma:
				#if User.objects.filter(username=username.cleaned_data['username']).exists():
				#	'''mensagem = 'Nome de usuario já existe'
				#	context = {
				#		'form':form,
				#		'mensagem':mensagem
				#	}
				#	return render(request, 'a/user_create.html', context)'''
				#else:
				user = User.objects.create_user(username = username, first_name = first_name, last_name = last_name, email = email, password = password, is_superuser = False, is_staff = False, is_active = True)
				user.save()
				usuario = Usuario(user = user, cpf = cpf)
				usuario.save()
				assign_role(user,'usuario')
				return redirect('a:user_login')
				
			else:
				mensagem = 'As senhas não combinam'
				context = {
					'form':form,
					'mensagem':mensagem
				}
				return render(request, 'a/user_create.html', context)


		else:
			mensagem = 'Preencha os campos corretamente'
			context = {
				'form':form,
				'mensagem':mensagem
			}
			return render(request, 'a/user_create.html', context)

	else:
		form = UsuarioForm()
		context={'form': form}
		return render(request, 'a/user_create.html', context)


def user_login(request):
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
	logout(request)
	return redirect('index')

@login_required
def user_update(requeste,user_id):
	user= get_object_or_404(User, pk=user_id)
	if request.method == "POST":
		form = UsuarioForm(user)
		if form.is_valid():
			form.save()
		context={

		}
		return render(request, 'a/user_update.html', context)