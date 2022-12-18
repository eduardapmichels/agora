from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from a.models.pasta_tematica import PastaTematica

def index(request):
	pastas = list(PastaTematica.objects.all())
	len_pastas = len(pastas)
	if len_pastas<5:
		pastas = pastas
	else:
		pastas = pastas[:5]

	context = {
		'pastas':pastas
	}
	return render(request, 'content.html', context)

def sobre(request):
	return render(request, 'sobre.html')