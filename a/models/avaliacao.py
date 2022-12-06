from .base import BaseModel
from django.db import models
from .texto import Texto
from django.core.validators import MaxValueValidator, MinValueValidator

class Avaliacao(BaseModel):
    """Avaliação"""
    texto = models.OneToOneField(Texto, on_delete = models.CASCADE)
    nota = models.FloatField(validators = [MinValueValidator(0.0), MaxValueValidator(10.0)])
    comentario = models.TextField(null = True, blank = True)

    class Meta():
        """É possível criar objetos AssuntoGeral"""
        abstract = False
    
    def __str__(self):
        """Método de exibição do objeto"""
        return '{}'.format(self.nota)