from django import forms
from a.models.usuario import Usuario

class ChangeRolePassForm(forms.Form):
	senha = forms.CharField(widget=forms.PasswordInput, label = 'Senha')