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
    UnidadeMedidaForm, CategoriaForm, FornecedorForm,
    ProdutoForm, ClienteForm, MovimentacaoEstoqueForm, BuscaForm
)


# ==================== CRUD UNIDADES DE MEDIDA ====================

@login_required
def unidade_list(request):
    """
    Lista todas as unidades de medida
    Inclui funcionalidade de busca e paginação
    """
    form_busca = BuscaForm(request.GET)
    unidades = UnidadeMedida.objects.all()
    
    # Aplicar filtro de busca se fornecido
    if form_busca.is_valid() and form_busca.cleaned_data.get('busca'):
        busca = form_busca.cleaned_data['busca']
        unidades = unidades.filter(
            Q(nome_unidade__icontains=busca) | Q(sigla__icontains=busca)
        )
    
    # Paginação
    paginator = Paginator(unidades, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form_busca': form_busca,
        'titulo': 'Unidades de Medida'
    }
    
    return render(request, 'app_estoque/unidade_list.html', context)


@login_required
def unidade_create(request):
    """
    Cria uma nova unidade de medida
    Processa o formulário e salva no banco
    """
    if request.method == 'POST':
        form = UnidadeMedidaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Unidade de medida criada com sucesso!')
            return redirect('estoque:unidade_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = UnidadeMedidaForm()
    
    context = {
        'form': form,
        'titulo': 'Nova Unidade de Medida',
        'botao_texto': 'Criar'
    }
    
    return render(request, 'app_estoque/unidade_form.html', context)


@login_required
def unidade_update(request, pk):
    """
    Atualiza uma unidade de medida existente
    Carrega os dados atuais e permite edição
    """
    unidade = get_object_or_404(UnidadeMedida, pk=pk)
    
    if request.method == 'POST':
        form = UnidadeMedidaForm(request.POST, instance=unidade)
        if form.is_valid():
            form.save()
            messages.success(request, 'Unidade de medida atualizada com sucesso!')
            return redirect('estoque:unidade_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = UnidadeMedidaForm(instance=unidade)
    
    context = {
        'form': form,
        'titulo': f'Editar {unidade.nome_unidade}',
        'botao_texto': 'Atualizar'
    }
    
    return render(request, 'app_estoque/unidade_form.html', context)


@login_required
def unidade_delete(request, pk):
    """
    Remove uma unidade de medida
    Verifica se pode ser deletada (sem produtos associados)
    """
    unidade = get_object_or_404(UnidadeMedida, pk=pk)
    
    # Verifica se há produtos usando esta unidade
    produtos_vinculados = Produto.objects.filter(unidade=unidade).count()
    
    if request.method == 'POST':
        if produtos_vinculados > 0:
            messages.error(
                request, 
                f'Não é possível deletar esta unidade. '
                f'Existem {produtos_vinculados} produto(s) vinculado(s).'
            )
        else:
            unidade.delete()
            messages.success(request, 'Unidade de medida removida com sucesso!')
        return redirect('estoque:unidade_list')
    
    context = {
        'unidade': unidade,
        'produtos_vinculados': produtos_vinculados
    }
    
    return render(request, 'app_estoque/unidade_confirm_delete.html', context)


# ==================== CRUD CATEGORIAS ====================

@login_required
def categoria_list(request):
    """
    Lista todas as categorias
    Inclui funcionalidade de busca e paginação
    """
    form_busca = BuscaForm(request.GET)
    categorias = Categoria.objects.all()
    
    # Aplicar filtro de busca se fornecido
    if form_busca.is_valid() and form_busca.cleaned_data.get('busca'):
        busca = form_busca.cleaned_data['busca']
        categorias = categorias.filter(
            Q(nome_categoria__icontains=busca) | Q(descricao__icontains=busca)
        )
    
    # Paginação
    paginator = Paginator(categorias, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form_busca': form_busca,
        'titulo': 'Categorias'
    }
    
    return render(request, 'app_estoque/categoria_list.html', context)


@login_required
def categoria_create(request):
    """
    Cria uma nova categoria
    Processa o formulário e salva no banco
    """
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria criada com sucesso!')
            return redirect('estoque:categoria_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = CategoriaForm()
    
    context = {
        'form': form,
        'titulo': 'Nova Categoria',
        'botao_texto': 'Criar'
    }
    
    return render(request, 'app_estoque/categoria_form.html', context)


@login_required
def categoria_update(request, pk):
    """
    Atualiza uma categoria existente
    Carrega os dados atuais e permite edição
    """
    categoria = get_object_or_404(Categoria, pk=pk)
    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria atualizada com sucesso!')
            return redirect('estoque:categoria_list')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = CategoriaForm(instance=categoria)
    
    context = {
        'form': form,
        'titulo': f'Editar {categoria.nome_categoria}',
        'botao_texto': 'Atualizar'
    }
    
    return render(request, 'app_estoque/categoria_form.html', context)


@login_required
def categoria_delete(request, pk):
    """
    Remove uma categoria
    Verifica se pode ser deletada (sem produtos associados)
    """
    categoria = get_object_or_404(Categoria, pk=pk)
    
    # Verifica se há produtos usando esta categoria
    produtos_vinculados = Produto.objects.filter(categoria=categoria).count()
    
    if request.method == 'POST':
        if produtos_vinculados > 0:
            messages.error(
                request, 
                f'Não é possível deletar esta categoria. '
                f'Existem {produtos_vinculados} produto(s) vinculado(s).'
            )
        else:
            categoria.delete()
            messages.success(request, 'Categoria removida com sucesso!')
        return redirect('estoque:categoria_list')
    
    context = {
        'categoria': categoria,
        'produtos_vinculados': produtos_vinculados
    }
    
    return render(request, 'app_estoque/categoria_confirm_delete.html', context)
