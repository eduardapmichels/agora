from a.models.pasta_tematica import PastaTematica
from .base import BaseModel
from django.db import models
from a.models.assunto_geral import AssuntoGeral
from django.contrib.auth.models import User

'''
def get_pasta():
    try:
        pasta = PastaTematica.objects.get(topico = 'Pasta Tematica não definida')
    except ValueError:
        try:
            pasta = PastaTematica(topico = 'Pasta Tematica não definida', assunto_geral = 'Assunto Geral não definido')
        except ValueError:
            assunto = AssuntoGeral(assunto = 'Assunto Geral não definido')
            pasta = PastaTematica(topico = 'Pasta Tematica não definida', assunto_geral = 'Assunto Geral não definido')
    
    return pasta'''


class Texto(BaseModel):
    """Textos"""
    titulo = models.CharField(max_length = 50)
    resumo = models.TextField(null=True, blank = False)
    pasta_tematica = models.ForeignKey(PastaTematica, on_delete = models.CASCADE)
    texto = models.TextField()
    ano_publicacao = models.PositiveIntegerField(null=True, blank = True)
    user =  models.ForeignKey(User, on_delete = models.SET_NULL, null=True, blank = False)

    class Meta():
        """É possível criar objetos AssuntoGeral"""
        abstract = False
    
    def __str__(self):
        """Método de exibição do objeto"""
        return self.titulo
