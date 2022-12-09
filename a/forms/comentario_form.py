from a.models.comentario import Comentario
from django import forms


class ComentarioForm(forms.ModelForm):
    """Documentação"""
    class Meta:
        model = Comentario
        fields = ['descricao']

