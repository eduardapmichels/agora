from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from django.contrib.auth.models import User
from a.models.curso import Curso
from a.forms.curso_form import CursoForm
from rolepermissions.checkers import has_role


@has_role_decorator('professor')
def curso_list(request):
    cursos = Curso.objects.all()
    context = {
        'cursos':cursos
    }
    return render(request,'a/curso_list.html', context)

@has_role_decorator('professor')
def curso_create(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('a:curso_list')

        else:
            context = {'form_curso': form}
            return render(request, 'a/curso_create.html', context)

    else:
        form = CursoForm()
        context = {'form_curso': form}
        return render(request,'a/curso_create.html', context)

@has_role_decorator('professor')
def curso_delete(request,curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    curso.delete()
    return redirect('a:curso_list')

@has_role_decorator('professor')
def curso_update(request, curso_id):
    curso = get_object_or_404(Curso, pk = curso_id)
    if request.method == 'POST':
        form = CursoForm(request.POST, instance = curso)
        if form.is_valid():
            form.save()
            return redirect('a:curso_list')

        else:
            context = {'form_curso': form, 'curso':curso}
            return render(request, 'a/curso_update.html', context)

    else:
        form = CursoForm(instance = curso)
        context = {'form_curso': form, 'curso':curso}
        return render(request,'a/curso_update.html', context)