from django import forms
from a.models.curso import Curso
from a.models.pasta_tematica import PastaTematica
from a.models.texto import Texto
class TextoForm(forms.ModelForm):
    """Documentação"""

    #titulo = forms.CharField(max_length=200, required = True)
    #resumo = forms.CharField(required = False)
    #pasta_tematica = forms.ModelChoiceField(queryset=PastaTematica.objects.all(), required = True)
    #texto = forms.CharField(required = True)
    #ano_publicacao = forms.IntegerField(required = True)
    #curso = forms.ModelChoiceField(queryset=Curso.objects.all(), required = False)
    #publico = forms.BooleanField()

    class Meta:
        model = Texto
        fields = "__all__"