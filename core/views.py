from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Projeto
from .forms import ProjetoForm


@login_required
def home(request):
    projetos = Projeto.objects.all()
    return render(request, 'core/home.html', {
        'projetos': projetos
    })


@login_required
def criar_projeto(request):
    form = ProjetoForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'core/projeto_form.html', {
        'form': form,
        'titulo': 'Novo Projeto'
    })


@login_required
def editar_projeto(request, id):
    projeto = get_object_or_404(Projeto, id=id)
    form = ProjetoForm(request.POST or None, instance=projeto)

    if form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'core/projeto_form.html', {
        'form': form,
        'titulo': 'Editar Projeto'
    })


@login_required
def excluir_projeto(request, id):
    projeto = get_object_or_404(Projeto, id=id)

    if request.method == 'POST':
        projeto.delete()
        return redirect('home')

    return render(request, 'core/confirmar_exclusao.html', {
        'projeto': projeto
    })

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .serializers import ProjetoSerializer


class ProjetoViewSet(ModelViewSet):
    queryset = Projeto.objects.all()
    serializer_class = ProjetoSerializer
    permission_classes = [IsAuthenticated]

from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.utils.timezone import now
from datetime import timedelta


@login_required
def dashboard(request):
    total_projetos = Projeto.objects.count()

    projetos_por_status = (
        Projeto.objects
        .values('status')
        .annotate(total=Count('id'))
    )

    projetos_recentes = Projeto.objects.order_by('-criado_em')[:5]

    projetos_ultimos_30_dias = Projeto.objects.filter(
        criado_em__gte=now() - timedelta(days=30)
    ).count()

    return render(request, 'core/dashboard.html', {
        'total_projetos': total_projetos,
        'projetos_por_status': projetos_por_status,
        'projetos_recentes': projetos_recentes,
        'projetos_ultimos_30_dias': projetos_ultimos_30_dias,
    })

from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import Projeto

@login_required
def dashboard(request):
    total = Projeto.objects.count()
    ativos = Projeto.objects.filter(status='ativo').count()
    finalizados = Projeto.objects.filter(status='finalizado').count()

    dados_grafico = Projeto.objects.values('status').annotate(total=Count('id'))

    return render(request, 'core/dashboard.html', {
        'total': total,
        'ativos': ativos,
        'finalizados': finalizados,
        'dados_grafico': dados_grafico
    })
