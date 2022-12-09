from a.models.pasta_tematica import PastaTematica
from .base import BaseModel
from django.db import models
from django.contrib.auth.models import User
from a.models.curso import Curso
from django.core.validators import MaxValueValidator, MinValueValidator
import datetime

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
    titulo = models.CharField(max_length = 200)
    resumo = models.TextField(null=True, blank = True, default=None)
    pasta_tematica = models.ForeignKey(PastaTematica, on_delete = models.SET_NULL, null = True, blank = False)
    texto = models.TextField()
    ano_publicacao = models.IntegerField(null=True, blank = False, validators = [MaxValueValidator(datetime.date.today().year), MinValueValidator(2017)])
    user =  models.ForeignKey(User, on_delete = models.SET_NULL, null=True, blank = False)
    curso = models.ForeignKey(Curso, on_delete = models.SET_NULL, null = True, blank = True)
    publico = models.BooleanField(default = False)
    avaliado = models.BooleanField(default = False)

    class Meta():
        """É possível criar objetos AssuntoGeral"""
        abstract = False
    
    def __str__(self):
        """Método de exibição do objeto"""
        return self.titulo
