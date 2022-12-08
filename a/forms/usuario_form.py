from django import forms
from a.models.usuario import Usuario
from django.contrib.auth.models import User

class UserForm(forms.ModelForm):
	'''Formulário para criação de um user'''

	class Meta:
		model = User
		fields = ['username', 'first_name', 'last_name', 'email', 'password']


class UsuarioForm(forms.ModelForm):
	class Meta:
		model = Usuario
		fields = ['cpf']
