from django import forms
from a.models.texto import Texto
from a.models.curso import Curso
from a.models.pasta_tematica import PastaTematica
from django.forms import ModelForm, CharField, TextInput


class TextoForm(forms.Form):
    """Documentação"""
    titulo = forms.CharField(max_length=200)
    resumo = forms.FileField(required=True)
    #pasta_tematica = forms.ModelChoiceField (PastaTematica, null=True, blank=False)
    texto = forms.FileField(required=True)
    #ano_publicacao = forms.PositiveIntegerField(null=True, blank=False)
    #curso = forms.ModelChoiceField (Curso, null=True, blank=True)
    publico = forms.BooleanField()