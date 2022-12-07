from a.models.texto import Comentario
from django import forms


class ComentarioForm(forms.ModelForm):
    """Documentação"""
    class Meta:
        model = Comentario
        fields = '__all__'

