from .base import BaseModel
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator
from .texto import Texto

class Usuario(BaseModel):
	user = models.OneToOneField(User, primary_key = True, on_delete = models.CASCADE)
	lattes = models.URLField(null = True, blank = True, unique = True)
	cpf = models.CharField(max_length = 11, unique = True, verbose_name = 'CPF', validators = [MinLengthValidator(11)])
	texto_favoritos = models.ManyToManyField(Texto)
	autores_favoritos = models.ManyToManyField(User, related_name = 'autores_favoritos')

	
	class Meta:
		abstract = False

	def __str__(self):
		return "{} {}: {}".format(self.user.first_name, self.user.last_name, self.user.username)

		