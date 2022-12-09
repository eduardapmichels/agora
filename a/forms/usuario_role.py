from django import forms

ROLE_CHOICES =(
	("autor", "Autor"),
	("professor", "Professor"),
	("usuario", "Usuário"),
)

class UsuarioRoleForm(forms.Form):
	role = forms.ChoiceField(choices = ROLE_CHOICES)