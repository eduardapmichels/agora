from a.models.avaliacao import Avaliacao
from django import forms


class AvaliacaoForm(forms.ModelForm):
    """Documentação"""
    class Meta:
        model = Avaliacao
        fields = ['comentario', 'nota']

