from django import forms
from a.models.usuario import Usuario
from django.contrib.auth.models import User
class UserUpdateForm(forms.ModelForm):
	'''Formulário para criação de um user'''
	class Meta:
		model = User
		fields = ['first_name', 'last_name', 'email']

class UsuarioUpdateForm(forms.ModelForm):
	class Meta:
		model = Usuario
		fields = ['cpf','lattes', 'foto']