from .base import BaseModel
from django.db import models

# iterable
NIVEL_CHOICES =(
	("Técnico", "Técnico"),
	("Graduação", "Graduação"),
	("Especialização", "Especialização"),
	("Mestrado", "Mestrado"),
	("Doutorado", "Doutorado"),
	("Pós-Doutorado", "Pós-Doutorado"),
	("FIC", "FIC"),
	("EJA", "EJA"),
)

class Curso(BaseModel):
	"""Curso do trabalho"""
	curso = models.CharField(max_length = 50)
	nivel = models.CharField(max_length = 50, choices = NIVEL_CHOICES)

	class Meta:
		abstract = False

	def __str__(self):
		return '{} em {}'.format(self.nivel, self.curso)