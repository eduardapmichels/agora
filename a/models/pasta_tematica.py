from a.models.assunto_geral import AssuntoGeral
from .base import BaseModel
from django.db import models

'''def get_assunto():
    try:
        assunto = AssuntoGeral.objects.get(assunto = 'Assunto Geral não definida')
    except:
        try:
            assunto = PastaTematica(topico = 'Pasta Tematica não definida', assunto = 'Assunto Geral não definido')
        except:
            assunto = AssuntoGeral(assunto = 'Assunto Geral não definido')
    
    return assunto'''


class PastaTematica(BaseModel):
    """Pastas específicas para texto"""
    topico = models.CharField(max_length = 50, unique = True)
    descricao = models.TextField(null=True, blank = True)
    observacao = models.CharField(null=True, blank = True, max_length = 650)
    assunto_geral = models.ForeignKey(AssuntoGeral,  on_delete = models.SET_NULL, null = True)

    class Meta():
        """É possível criar objetos Pasta temática"""
        abstract = False
    
    def __str__(self):
        """Método de exibição do objeto"""
        return self.topico