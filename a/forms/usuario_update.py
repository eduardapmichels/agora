from django import forms
from a.models.usuario import Usuario
from django.contrib.auth.models import User

class UserUpdateForm(forms.ModelForm):
	'''Formulário para criação de um user'''
	first_name = forms.CharField(required = True)
	last_name = forms.CharField(required=True)
	email = forms.EmailField(required=True)
	class Meta:
		model = User
		fields = ['first_name', 'last_name', 'email']

class UsuarioUpdateForm(forms.ModelForm):
	cpf = forms.CharField(required = True, max_length = 11)
	class Meta:
		model = Usuario
		fields = ['cpf','lattes']