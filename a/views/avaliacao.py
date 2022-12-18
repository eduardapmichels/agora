from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from a.models.texto import Texto
from a.models.avaliacao import Avaliacao
from a.forms.avaliacao_form import AvaliacaoForm
from rolepermissions.checkers import has_role


@has_role_decorator('professor')
def avaliacao_create(request, texto_id):
    texto = get_object_or_404(Texto, pk = texto_id)
    if request.method == 'POST':
        form = AvaliacaoForm(request.POST)
        nota = request.POST.get('nota')
        comentario = request.POST.get('comentario')
        if form.is_valid():
            avaliacao = Avaliacao(nota = nota, comentario = comentario, texto = texto)
            avaliacao.save()
            texto.avaliado = True
            texto.save()
            return redirect('a:texto_read', texto.id)

        else:
            context = {'texto': texto,'form_avaliacao': form}
            return render(request, 'a/avaliacao_create.html', context)

    else:
        form = AvaliacaoForm()
        context = {'texto': texto,'form_avaliacao': form}
        return render(request,'a/avaliacao_create.html', context)

@has_role_decorator('professor')
def avaliacao_delete(request,texto_id,avaliacao_id):
    texto = get_object_or_404(Texto, pk = texto_id)
    avaliacao = get_object_or_404(Avaliacao, pk = avaliacao_id)
    avaliacao.delete()
    texto.avaliado = False
    texto.save()
    return redirect('a:texto_read', texto_id)