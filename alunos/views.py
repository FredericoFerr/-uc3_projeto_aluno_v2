from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Aluno
from .forms import AlunoForm

#  Listagem
def lista_alunos(request):
    alunos = Aluno.objects.all().order_by('nome')
    return render(request, 'lista.html', {'alunos': alunos})

# Criar
def aluno_criar(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aluno criado com sucesso!')
            return redirect('lista_alunos')
    else:
        form = AlunoForm()
    return render(request, 'aluno_form.html', {'form': form, 'titulo': 'Novo Aluno'})

# Detalhe
def aluno_detalhe(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    return render(request, 'aluno_detalhe.html', {'aluno': aluno})

# Atualizar
def aluno_atualizar(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    if request.method == 'POST':
        form = AlunoForm(request.POST, instance=aluno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aluno atualizado com sucesso!')
            return redirect('lista_alunos')
    else:
        form = AlunoForm(instance=aluno)
    return render(request, 'aluno_form.html', {'form': form, 'titulo': 'Editar Aluno'})

# Deletar
def aluno_deletar(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    if request.method == 'POST':
        aluno.delete()
        messages.success(request, 'Aluno excluído com sucesso!')
        return redirect('lista_alunos')
    return render(request, 'aluno_deletar.html', {'aluno': aluno})
