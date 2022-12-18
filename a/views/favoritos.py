from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User, Group
from a.models.usuario import Usuario
from a.models.texto import Texto
from rolepermissions.checkers import has_role



def autores_texto_list(request):
    autores = User.objects.filter(groups__name='autor')
    textos = Texto.objects.all()
    user = request.user
    if user.is_authenticated:
        usuario = get_object_or_404(Usuario, pk = user.id)
        autores_favoritos = list(usuario.autores_favoritos.all())
        texto_favoritos = list(usuario.texto_favoritos.all())

        context = {
            'autores': autores,
            'textos': textos,
            'user': user,
            'usuario':usuario,
            'autores_favoritos':autores_favoritos,
            'texto_favoritos': texto_favoritos
        }
    else:
        context = {
            'autores': autores,
            'textos': textos,
            'user': user
        }
    return render(request, 'a/autores_texto_list.html', context)

@login_required
def adicionar_autor_favorito(request, autor_id):
    autor_id = get_object_or_404(User, pk = autor_id)
    usuario = get_object_or_404(Usuario, pk = request.user.id)
    usuario.autores_favoritos.add(autor_id)

    return redirect('a:autores_texto_list')

@login_required
def remover_autor_favorito(request, autor_id):
    autor_id = get_object_or_404(User, pk = autor_id)
    usuario = get_object_or_404(Usuario, pk = request.user.id)
    usuario.autores_favoritos.remove(autor_id)

    return redirect('a:autores_texto_list')


@login_required
def adicionar_texto_favorito(request, texto_id):
    texto_id = get_object_or_404(Texto, pk = texto_id)
    usuario = get_object_or_404(Usuario, pk = request.user.id)
    usuario.texto_favoritos.add(texto_id)

    return redirect('a:autores_texto_list')

@login_required
def remover_texto_favorito(request, texto_id):
    texto_id = get_object_or_404(Texto, pk = texto_id)
    usuario = get_object_or_404(Usuario, pk = request.user.id)
    usuario.texto_favoritos.remove(texto_id)

    return redirect('a:autores_texto_list')

@login_required
def favoritos(request, user_id):
    user = get_object_or_404(User, pk = user_id)
    if request.user == user:
        usuario = get_object_or_404(Usuario, pk = user_id)
        autores_favoritos = usuario.autores_favoritos.all()
        texto_favoritos = usuario.texto_favoritos.all()
        context = {
            'autores_favoritos':autores_favoritos,
            'texto_favoritos': texto_favoritos
        }
        return render(request, 'a/favoritos.html', context)

    else:
        return ('index')


def autor_textos(request, autor_id):
    autor = get_object_or_404(User, pk = autor_id)
    if has_role(autor, ['autor']):
        textos = Texto.objects.filter(user = autor)
        context = {
            'autor':autor,
            'textos':textos
        }
        return render(request, 'a/autor_textos.html', context)
    else:
        context = {
            'mensagem':'Esse usuário não é um autor'
        }
        return render(request, 'a/autor_textos.html', context)