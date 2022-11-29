from django import forms
from django.forms import ModelForm, CharField, TextInput
from a.models.usuario import Usuario
from django.contrib.auth.models import User

class UsuarioForm(forms.Form):
	'''Formulário para criação de um user'''

	username = forms.CharField(max_length = 150, required = True, label="Nome de usuário")
	first_name = forms.CharField(max_length = 100, required = True, label="Nome")
	last_name = forms.CharField(max_length = 100, required = True, label="Sobrenome")
	cpf = forms.CharField(max_length = 100, required = True, widget=TextInput(attrs={'type':'number'}), label="CPF")
	email = forms.EmailField(required = True,label="E-mail" )
	password = forms.CharField(required = True, widget = forms.PasswordInput(), label="Senha")
	password_confirma = forms.CharField(required = True, widget = forms.PasswordInput(), label="Confirmar senha")
