from django.urls import path
from . import views
from .views_crud import (
    unidade_list, unidade_create, unidade_update, unidade_delete,
    categoria_list, categoria_create, categoria_update, categoria_delete
)
from .views_produtos import (
    fornecedor_list, fornecedor_create, fornecedor_update, fornecedor_delete,
    produto_list, produto_create, produto_update, produto_delete, produto_detail,
    cliente_list, cliente_create, cliente_update, cliente_delete,
    movimentacao_list, movimentacao_create, get_produto_info
)

app_name = 'estoque'

urlpatterns = [
    # ==================== AUTENTICAÇÃO ====================
    # URLs para login e logout do sistema
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # ==================== DASHBOARD ====================
    # Página principal com estatísticas do sistema
    path('', views.dashboard, name='dashboard'),
    
    # ==================== UNIDADES DE MEDIDA ====================
    # CRUD completo para unidades de medida
    path('unidades/', unidade_list, name='unidade_list'),
    path('unidades/nova/', unidade_create, name='unidade_create'),
    path('unidades/<int:pk>/editar/', unidade_update, name='unidade_update'),
    path('unidades/<int:pk>/deletar/', unidade_delete, name='unidade_delete'),
    
    # ==================== CATEGORIAS ====================
    # CRUD completo para categorias de produtos
    path('categorias/', categoria_list, name='categoria_list'),
    path('categorias/nova/', categoria_create, name='categoria_create'),
    path('categorias/<int:pk>/editar/', categoria_update, name='categoria_update'),
    path('categorias/<int:pk>/deletar/', categoria_delete, name='categoria_delete'),
    
    # ==================== FORNECEDORES ====================
    # CRUD completo para fornecedores
    path('fornecedores/', fornecedor_list, name='fornecedor_list'),
    path('fornecedores/novo/', fornecedor_create, name='fornecedor_create'),
    path('fornecedores/<int:pk>/editar/', fornecedor_update, name='fornecedor_update'),
    path('fornecedores/<int:pk>/deletar/', fornecedor_delete, name='fornecedor_delete'),
    
    # ==================== PRODUTOS ====================
    # CRUD completo para produtos
    path('produtos/', produto_list, name='produto_list'),
    path('produtos/novo/', produto_create, name='produto_create'),
    path('produtos/<int:pk>/', produto_detail, name='produto_detail'),
    path('produtos/<int:pk>/editar/', produto_update, name='produto_update'),
    path('produtos/<int:pk>/deletar/', produto_delete, name='produto_delete'),
    
    # ==================== CLIENTES ====================
    # CRUD completo para clientes
    path('clientes/', cliente_list, name='cliente_list'),
    path('clientes/novo/', cliente_create, name='cliente_create'),
    path('clientes/<int:pk>/editar/', cliente_update, name='cliente_update'),
    path('clientes/<int:pk>/deletar/', cliente_delete, name='cliente_delete'),
    
    # ==================== MOVIMENTAÇÕES DE ESTOQUE ====================
    # Gestão de movimentações de estoque
    path('movimentacoes/', movimentacao_list, name='movimentacao_list'),
    path('movimentacoes/nova/', movimentacao_create, name='movimentacao_create'),
    
    # ==================== AJAX ENDPOINTS ====================
    # Endpoints para requisições AJAX
    path('api/produto/<int:produto_id>/', get_produto_info, name='get_produto_info'),
]
