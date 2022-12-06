from django import forms
from a.models.texto import Texto
from a.models.curso import Curso
from a.models.pasta_tematica import PastaTematica

class TextoForm(forms.Form):
    """Documentação"""
    titulo = forms.CharField(max_length=200)
    resumo = forms.TextField(null=True, blank=True)
    pasta_tematica = forms.ModelChoiceField (PastaTematica, null=True, blank=False)
    texto = forms.TextField()
    ano_publicacao = forms.PositiveIntegerField(null=True, blank=False)
    curso = forms.ModelChoiceField (Curso, null=True, blank=True)
    publico = forms.BooleanField(default=False)