from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum, Count, F
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from .models import (
    UnidadeMedida, Categoria, Fornecedor, Produto, 
    Cliente, MovimentacaoEstoque, ImagemProduto
)
from .forms import (
    LoginForm, UnidadeMedidaForm, CategoriaForm, FornecedorForm,
    ProdutoForm, ClienteForm, MovimentacaoEstoqueForm, ImagemProdutoForm, BuscaForm
)


def login_view(request):
    """
    View para autenticação de usuários
    Gerencia o login no sistema
    """
    if request.user.is_authenticated:
        return redirect('estoque:dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bem-vindo, {user.first_name or user.username}!')
                return redirect('estoque:dashboard')
            else:
                messages.error(request, 'Usuário ou senha incorretos.')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = LoginForm()
    
    return render(request, 'app_estoque/login.html', {'form': form})


@login_required
def logout_view(request):
    """
    View para logout de usuários
    Desconecta o usuário e redireciona para login
    """
    logout(request)
    messages.info(request, 'Você foi desconectado com sucesso.')
    return redirect('estoque:login')


@login_required
def dashboard(request):
    """
    Página principal do sistema
    Exibe estatísticas e resumos do estoque
    """
    # Estatísticas gerais do sistema
    total_produtos = Produto.objects.count()
    produtos_baixo_estoque = Produto.objects.filter(
        estoque_atual__lte=F('estoque_minimo')
    ).count()
    total_fornecedores = Fornecedor.objects.count()
    total_clientes = Cliente.objects.count()
    
    # Produtos com estoque baixo
    produtos_baixo_estoque_lista = Produto.objects.filter(
        estoque_atual__lte=F('estoque_minimo')
    )[:5]
    
    # Movimentações recentes
    movimentacoes_recentes = MovimentacaoEstoque.objects.select_related(
        'produto', 'fornecedor', 'cliente'
    ).order_by('-data_movimentacao')[:10]
    
    # Estatísticas de movimentação do mês
    mes_atual = timezone.now().month
    ano_atual = timezone.now().year
    
    movimentacoes_mes = MovimentacaoEstoque.objects.filter(
        data_movimentacao__year=ano_atual,
        data_movimentacao__month=mes_atual
    )
    
    entradas_mes = movimentacoes_mes.filter(tipo_movimentacao='ENTRADA').aggregate(
        total=Sum('quantidade')
    )['total'] or 0
    
    saidas_mes = movimentacoes_mes.filter(tipo_movimentacao='SAIDA').aggregate(
        total=Sum('quantidade')
    )['total'] or 0
    
    context = {
        'total_produtos': total_produtos,
        'produtos_baixo_estoque': produtos_baixo_estoque,
        'total_fornecedores': total_fornecedores,
        'total_clientes': total_clientes,
        'produtos_baixo_estoque_lista': produtos_baixo_estoque_lista,
        'movimentacoes_recentes': movimentacoes_recentes,
        'entradas_mes': entradas_mes,
        'saidas_mes': saidas_mes,
    }
    
    return render(request, 'app_estoque/dashboard.html', context)