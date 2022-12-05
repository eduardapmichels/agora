from django import forms
from a.models.texto import Texto

class TextoForm(form.ModelForms):
    """Documentação"""
    class Meta:
        """Documentação"""
        model = Texto
        exclude = ['user']