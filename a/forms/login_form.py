from django import forms

class LoginForm(forms.Form):
	'''Formulário para log in'''
	username = forms.CharField(max_length = 150, required = True, label="Nome de usuário")
	senha = forms.CharField(widget=forms.PasswordInput, label="Senha")