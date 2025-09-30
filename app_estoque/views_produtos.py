from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum, Count, F
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import (
    UnidadeMedida, Categoria, Fornecedor, Produto, 
    Cliente, MovimentacaoEstoque, ImagemProduto
)
from .forms import (
    FornecedorForm, ProdutoForm, ClienteForm, MovimentacaoEstoqueForm, BuscaForm
)


# ==================== CRUD FORNECEDORES ====================

@login_required
def fornecedor_list(request):
    """
    Lista todos os fornecedores
    Inclui funcionalidade de busca e paginação
    """
    form_busca = BuscaForm(request.GET)
    fornecedores = Fornecedor.objects.all()
    
    # Aplicar filtro de busca se fornecido
    if form_busca.is_valid() and form_busca.cleaned_data.get('busca'):
        busca = form_busca.cleaned_data['busca']
        fornecedores = fornecedores.filter(
            Q(nome_fantasia__icontains=busca) | 
            Q(razao_social__icontains=busca) |
            Q(cnpj__icontains=busca)
        )
    
    # Paginação
    paginator = Paginator(fornecedores, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form_busca': form_busca,
        'titulo': 'Fornecedores'
    }
    
    return render(request, 'app_estoque/fornecedor_list.html', context)


@login_required
def fornecedor_create(request):
    """
    Cria um novo fornecedor
    Processa o formulário e salva no banco
    """
    if request.method == 'POST':
        form = FornecedorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fornecedor criado com sucesso!')
            return redirect('estoque:fornecedor_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = FornecedorForm()
    
    context = {
        'form': form,
        'titulo': 'Novo Fornecedor',
        'botao_texto': 'Criar'
    }
    
    return render(request, 'app_estoque/fornecedor_form.html', context)


@login_required
def fornecedor_update(request, pk):
    """
    Atualiza um fornecedor existente
    Carrega os dados atuais e permite edição
    """
    fornecedor = get_object_or_404(Fornecedor, pk=pk)
    
    if request.method == 'POST':
        form = FornecedorForm(request.POST, instance=fornecedor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fornecedor atualizado com sucesso!')
            return redirect('estoque:fornecedor_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = FornecedorForm(instance=fornecedor)
    
    context = {
        'form': form,
        'titulo': f'Editar {fornecedor.nome_fantasia}',
        'botao_texto': 'Atualizar'
    }
    
    return render(request, 'app_estoque/fornecedor_form.html', context)


@login_required
def fornecedor_delete(request, pk):
    """
    Remove um fornecedor
    Verifica se pode ser deletado (sem produtos associados)
    """
    fornecedor = get_object_or_404(Fornecedor, pk=pk)
    
    # Verifica se há produtos usando este fornecedor
    produtos_vinculados = Produto.objects.filter(fornecedor_principal=fornecedor).count()
    
    if request.method == 'POST':
        if produtos_vinculados > 0:
            messages.error(
                request, 
                f'Não é possível deletar este fornecedor. '
                f'Existem {produtos_vinculados} produto(s) vinculado(s).'
            )
        else:
            fornecedor.delete()
            messages.success(request, 'Fornecedor removido com sucesso!')
        return redirect('estoque:fornecedor_list')
    
    context = {
        'fornecedor': fornecedor,
        'produtos_vinculados': produtos_vinculados
    }
    
    return render(request, 'app_estoque/fornecedor_confirm_delete.html', context)


# ==================== CRUD PRODUTOS ====================

@login_required
def produto_list(request):
    """
    Lista todos os produtos
    Inclui funcionalidade de busca, filtros e paginação
    """
    form_busca = BuscaForm(request.GET)
    produtos = Produto.objects.select_related('categoria', 'fornecedor_principal', 'unidade')
    
    # Aplicar filtro de busca se fornecido
    if form_busca.is_valid() and form_busca.cleaned_data.get('busca'):
        busca = form_busca.cleaned_data['busca']
        produtos = produtos.filter(
            Q(nome_produto__icontains=busca) | 
            Q(sku__icontains=busca) |
            Q(descricao__icontains=busca)
        )
    
    # Filtro por categoria
    categoria_id = request.GET.get('categoria')
    if categoria_id:
        produtos = produtos.filter(categoria_id=categoria_id)
    
    # Filtro por status de estoque
    estoque_status = request.GET.get('estoque')
    if estoque_status == 'baixo':
        produtos = produtos.filter(estoque_atual__lte=F('estoque_minimo'))
    elif estoque_status == 'zerado':
        produtos = produtos.filter(estoque_atual=0)
    
    # Paginação
    paginator = Paginator(produtos, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Para filtros
    categorias = Categoria.objects.all()
    
    context = {
        'page_obj': page_obj,
        'form_busca': form_busca,
        'categorias': categorias,
        'titulo': 'Produtos'
    }
    
    return render(request, 'app_estoque/produto_list.html', context)


@login_required
def produto_create(request):
    """
    Cria um novo produto
    Processa o formulário e salva no banco
    """
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto criado com sucesso!')
            return redirect('estoque:produto_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = ProdutoForm()
    
    context = {
        'form': form,
        'titulo': 'Novo Produto',
        'botao_texto': 'Criar'
    }
    
    return render(request, 'app_estoque/produto_form.html', context)


@login_required
def produto_update(request, pk):
    """
    Atualiza um produto existente
    Carrega os dados atuais e permite edição
    """
    produto = get_object_or_404(Produto, pk=pk)
    
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto atualizado com sucesso!')
            return redirect('estoque:produto_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = ProdutoForm(instance=produto)
    
    context = {
        'form': form,
        'titulo': f'Editar {produto.nome_produto}',
        'botao_texto': 'Atualizar'
    }
    
    return render(request, 'app_estoque/produto_form.html', context)


@login_required
def produto_delete(request, pk):
    """
    Remove um produto
    Verifica se pode ser deletado (sem movimentações associadas)
    """
    produto = get_object_or_404(Produto, pk=pk)
    
    # Verifica se há movimentações usando este produto
    movimentacoes_vinculadas = MovimentacaoEstoque.objects.filter(produto=produto).count()
    
    if request.method == 'POST':
        if movimentacoes_vinculadas > 0:
            messages.error(
                request, 
                f'Não é possível deletar este produto. '
                f'Existem {movimentacoes_vinculadas} movimentação(ões) vinculada(s).'
            )
        else:
            produto.delete()
            messages.success(request, 'Produto removido com sucesso!')
        return redirect('estoque:produto_list')
    
    context = {
        'produto': produto,
        'movimentacoes_vinculadas': movimentacoes_vinculadas
    }
    
    return render(request, 'app_estoque/produto_confirm_delete.html', context)


@login_required
def produto_detail(request, pk):
    """
    Exibe detalhes de um produto
    Inclui histórico de movimentações
    """
    produto = get_object_or_404(Produto, pk=pk)
    
    # Histórico de movimentações
    movimentacoes = MovimentacaoEstoque.objects.filter(produto=produto).order_by('-data_movimentacao')
    
    # Paginação do histórico
    paginator = Paginator(movimentacoes, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'produto': produto,
        'page_obj': page_obj
    }
    
    return render(request, 'app_estoque/produto_detail.html', context)


# ==================== CRUD CLIENTES ====================

@login_required
def cliente_list(request):
    """
    Lista todos os clientes
    Inclui funcionalidade de busca e paginação
    """
    form_busca = BuscaForm(request.GET)
    clientes = Cliente.objects.all()
    
    # Aplicar filtro de busca se fornecido
    if form_busca.is_valid() and form_busca.cleaned_data.get('busca'):
        busca = form_busca.cleaned_data['busca']
        clientes = clientes.filter(
            Q(nome__icontains=busca) | 
            Q(documento__icontains=busca) |
            Q(email__icontains=busca)
        )
    
    # Paginação
    paginator = Paginator(clientes, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form_busca': form_busca,
        'titulo': 'Clientes'
    }
    
    return render(request, 'app_estoque/cliente_list.html', context)


@login_required
def cliente_create(request):
    """
    Cria um novo cliente
    Processa o formulário e salva no banco
    """
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente criado com sucesso!')
            return redirect('estoque:cliente_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = ClienteForm()
    
    context = {
        'form': form,
        'titulo': 'Novo Cliente',
        'botao_texto': 'Criar'
    }
    
    return render(request, 'app_estoque/cliente_form.html', context)


@login_required
def cliente_update(request, pk):
    """
    Atualiza um cliente existente
    Carrega os dados atuais e permite edição
    """
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente atualizado com sucesso!')
            return redirect('estoque:cliente_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = ClienteForm(instance=cliente)
    
    context = {
        'form': form,
        'titulo': f'Editar {cliente.nome}',
        'botao_texto': 'Atualizar'
    }
    
    return render(request, 'app_estoque/cliente_form.html', context)


@login_required
def cliente_delete(request, pk):
    """
    Remove um cliente
    Verifica se pode ser deletado (sem movimentações associadas)
    """
    cliente = get_object_or_404(Cliente, pk=pk)
    
    # Verifica se há movimentações usando este cliente
    movimentacoes_vinculadas = MovimentacaoEstoque.objects.filter(cliente=cliente).count()
    
    if request.method == 'POST':
        if movimentacoes_vinculadas > 0:
            messages.error(
                request, 
                f'Não é possível deletar este cliente. '
                f'Existem {movimentacoes_vinculadas} movimentação(ões) vinculada(s).'
            )
        else:
            cliente.delete()
            messages.success(request, 'Cliente removido com sucesso!')
        return redirect('estoque:cliente_list')
    
    context = {
        'cliente': cliente,
        'movimentacoes_vinculadas': movimentacoes_vinculadas
    }
    
    return render(request, 'app_estoque/cliente_confirm_delete.html', context)


# ==================== MOVIMENTAÇÕES DE ESTOQUE ====================

@login_required
def movimentacao_list(request):
    """
    Lista todas as movimentações de estoque
    Inclui funcionalidade de busca, filtros e paginação
    """
    form_busca = BuscaForm(request.GET)
    movimentacoes = MovimentacaoEstoque.objects.select_related(
        'produto', 'fornecedor', 'cliente'
    ).order_by('-data_movimentacao')
    
    # Aplicar filtro de busca se fornecido
    if form_busca.is_valid() and form_busca.cleaned_data.get('busca'):
        busca = form_busca.cleaned_data['busca']
        movimentacoes = movimentacoes.filter(
            Q(produto__nome_produto__icontains=busca) |
            Q(observacao__icontains=busca) |
            Q(referencia_origem__icontains=busca)
        )
    
    # Filtro por tipo de movimentação
    tipo = request.GET.get('tipo')
    if tipo:
        movimentacoes = movimentacoes.filter(tipo_movimentacao=tipo)
    
    # Filtro por produto
    produto_id = request.GET.get('produto')
    if produto_id:
        movimentacoes = movimentacoes.filter(produto_id=produto_id)
    
    # Paginação
    paginator = Paginator(movimentacoes, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Para filtros
    produtos = Produto.objects.all()
    
    context = {
        'page_obj': page_obj,
        'form_busca': form_busca,
        'produtos': produtos,
        'titulo': 'Movimentações de Estoque'
    }
    
    return render(request, 'app_estoque/movimentacao_list.html', context)


@login_required
def movimentacao_create(request):
    """
    Cria uma nova movimentação de estoque
    Processa o formulário e salva no banco
    """
    if request.method == 'POST':
        form = MovimentacaoEstoqueForm(request.POST)
        if form.is_valid():
            movimentacao = form.save()
            messages.success(
                request, 
                f'Movimentação registrada com sucesso! '
                f'Estoque atual do produto: {movimentacao.produto.estoque_atual}'
            )
            return redirect('estoque:movimentacao_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = MovimentacaoEstoqueForm()
    
    context = {
        'form': form,
        'titulo': 'Nova Movimentação',
        'botao_texto': 'Registrar'
    }
    
    return render(request, 'app_estoque/movimentacao_form.html', context)


# ==================== AJAX VIEWS ====================

@login_required
@require_http_methods(["GET"])
def get_produto_info(request, produto_id):
    """
    View AJAX para obter informações de um produto
    Retorna dados em JSON para uso em JavaScript
    """
    try:
        produto = Produto.objects.get(pk=produto_id)
        data = {
            'nome': produto.nome_produto,
            'estoque_atual': produto.estoque_atual,
            'preco_custo': float(produto.preco_custo) if produto.preco_custo else None,
            'preco_venda': float(produto.preco_venda),
            'unidade': produto.unidade.sigla
        }
        return JsonResponse(data)
    except Produto.DoesNotExist:
        return JsonResponse({'error': 'Produto não encontrado'}, status=404)
