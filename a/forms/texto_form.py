from a.models.texto import Texto
from a.models.curso import Curso
from a.models.pasta_tematica import PastaTematica
from django import forms

class TextoForm(forms.ModelForm):
    """Documentação"""
    class Meta:
        model = Texto
        fields = ['titulo', 'resumo', 'pasta_tematica', 'texto', 'ano_publicacao', 'curso', 'publico', 'palavras_chave']

