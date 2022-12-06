from django import forms
from a.models.assunto_geral import AssuntoGeral
from django.forms import ModelForm


class AssuntoGeralForm(forms.ModelForm):
    """Documentação"""

    class Meta:
        model= AssuntoGeral
        fields = '__all__'
