from django import forms
from a.models.texto import Texto

class TextoForm(forms.ModelForm):
    """Documentação"""
    class Meta:
        """Documentação"""
        model = Texto
        exclude = ['user']