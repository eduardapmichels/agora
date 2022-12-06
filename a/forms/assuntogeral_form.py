from django import forms
from a.models.assunto_geral import AssuntoGeral
from django.forms import ModelForm, CharField, TextInput


class AssuntoGeralForm(forms.Form):
    """Documentação"""
    model= AssuntoGeral
    fields= '__all__'
