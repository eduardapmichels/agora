from django import forms
from a.models.pasta_tematica import PastaTematica

class PastaTematicaForm(forms.ModelForm):
    """Documentação"""

    class Meta:
        model= PastaTematica
        fields = '__all__'