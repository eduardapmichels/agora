from a.models.curso import Curso
from django import forms


class CursoForm(forms.ModelForm):
    """Documentação"""
    class Meta:
        model = Curso
        fields = '__all__'

