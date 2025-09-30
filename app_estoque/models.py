from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.utils import timezone


class UnidadeMedida(models.Model):
    """
    Modelo para armazenar as unidades de medida dos produtos
    Exemplos: UN (unidade), KG (quilograma), CAIXA, L (litro)
    """
    nome_unidade = models.CharField(
        max_length=50, 
        unique=True,
        verbose_name="Nome da Unidade",
        help_text="Nome completo da unidade de medida (ex: Quilograma)"
    )
    sigla = models.CharField(
        max_length=10, 
        unique=True,
        verbose_name="Sigla",
        help_text="Sigla da unidade (ex: KG)"
    )
    
    class Meta:
        verbose_name = "Unidade de Medida"
        verbose_name_plural = "Unidades de Medida"
        ordering = ['nome_unidade']
    
    def __str__(self):
        return f"{self.nome_unidade} ({self.sigla})"


class Categoria(models.Model):
    """
    Modelo para categorizar os produtos
    Permite organizar produtos por tipo ou família
    """
    nome_categoria = models.CharField(
        max_length=100, 
        unique=True,
        verbose_name="Nome da Categoria",
        help_text="Nome da categoria do produto"
    )
    descricao = models.TextField(
        blank=True, 
        null=True,
        verbose_name="Descrição",
        help_text="Descrição detalhada da categoria"
    )
    
    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ['nome_categoria']
    
    def __str__(self):
        return self.nome_categoria


class Fornecedor(models.Model):
    """
    Modelo para armazenar informações dos fornecedores
    Contém dados de contato e identificação da empresa
    """
    nome_fantasia = models.CharField(
        max_length=255,
        verbose_name="Nome Fantasia",
        help_text="Nome comercial da empresa"
    )
    razao_social = models.CharField(
        max_length=255, 
        unique=True,
        blank=True, 
        null=True,
        verbose_name="Razão Social",
        help_text="Razão social da empresa"
    )
    cnpj = models.CharField(
        max_length=20, 
        unique=True,
        blank=True, 
        null=True,
        verbose_name="CNPJ",
        help_text="CNPJ da empresa"
    )
    telefone = models.CharField(
        max_length=20,
        blank=True, 
        null=True,
        verbose_name="Telefone",
        help_text="Telefone de contato"
    )
    email = models.EmailField(
        max_length=100,
        blank=True, 
        null=True,
        verbose_name="E-mail",
        help_text="E-mail de contato"
    )
    endereco = models.TextField(
        blank=True, 
        null=True,
        verbose_name="Endereço",
        help_text="Endereço completo"
    )
    
    class Meta:
        verbose_name = "Fornecedor"
        verbose_name_plural = "Fornecedores"
        ordering = ['nome_fantasia']
    
    def __str__(self):
        return self.nome_fantasia


class Produto(models.Model):
    """
    Modelo principal para os produtos do estoque
    Contém todas as informações básicas do produto
    """
    nome_produto = models.CharField(
        max_length=255,
        verbose_name="Nome do Produto",
        help_text="Nome do produto"
    )
    sku = models.CharField(
        max_length=50, 
        unique=True,
        verbose_name="SKU",
        help_text="Stock Keeping Unit - Código único do produto"
    )
    descricao = models.TextField(
        blank=True, 
        null=True,
        verbose_name="Descrição",
        help_text="Descrição detalhada do produto"
    )
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.PROTECT,
        verbose_name="Categoria",
        help_text="Categoria do produto"
    )
    fornecedor_principal = models.ForeignKey(
        Fornecedor, 
        on_delete=models.SET_NULL,
        blank=True, 
        null=True,
        verbose_name="Fornecedor Principal",
        help_text="Fornecedor principal do produto"
    )
    unidade = models.ForeignKey(
        UnidadeMedida, 
        on_delete=models.PROTECT,
        verbose_name="Unidade de Medida",
        help_text="Unidade de medida do produto"
    )
    preco_custo = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        blank=True, 
        null=True,
        validators=[MinValueValidator(0)],
        verbose_name="Preço de Custo",
        help_text="Preço de custo do produto"
    )
    preco_venda = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Preço de Venda",
        help_text="Preço de venda do produto"
    )
    estoque_atual = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name="Estoque Atual",
        help_text="Quantidade atual em estoque"
    )
    estoque_minimo = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name="Estoque Mínimo",
        help_text="Quantidade mínima para alerta de estoque baixo"
    )
    data_cadastro = models.DateTimeField(
        default=timezone.now,
        verbose_name="Data de Cadastro",
        help_text="Data de cadastro do produto"
    )
    ativo = models.BooleanField(
        default=True,
        verbose_name="Ativo",
        help_text="Indica se o produto está ativo no sistema"
    )
    
    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ['nome_produto']
    
    def __str__(self):
        return f"{self.nome_produto} ({self.sku})"
    
    @property
    def estoque_baixo(self):
        """Verifica se o estoque está abaixo do mínimo"""
        return self.estoque_atual <= self.estoque_minimo


class ImagemProduto(models.Model):
    """
    Modelo para armazenar imagens dos produtos
    Permite múltiplas imagens por produto
    """
    produto = models.ForeignKey(
        Produto, 
        on_delete=models.CASCADE,
        related_name='imagens',
        verbose_name="Produto",
        help_text="Produto ao qual a imagem pertence"
    )
    nome_arquivo = models.CharField(
        max_length=255,
        verbose_name="Nome do Arquivo",
        help_text="Nome original do arquivo"
    )
    caminho_arquivo = models.CharField(
        max_length=500,
        verbose_name="Caminho do Arquivo",
        help_text="Caminho ou URL do arquivo no servidor"
    )
    mime_type = models.CharField(
        max_length=50,
        blank=True, 
        null=True,
        verbose_name="Tipo MIME",
        help_text="Tipo MIME do arquivo (ex: image/jpeg)"
    )
    e_principal = models.BooleanField(
        default=False,
        verbose_name="Imagem Principal",
        help_text="Define se é a imagem principal a ser exibida"
    )
    data_upload = models.DateTimeField(
        default=timezone.now,
        verbose_name="Data de Upload",
        help_text="Data de upload da imagem"
    )
    
    class Meta:
        verbose_name = "Imagem do Produto"
        verbose_name_plural = "Imagens dos Produtos"
        ordering = ['-e_principal', 'data_upload']
    
    def __str__(self):
        return f"{self.produto.nome_produto} - {self.nome_arquivo}"


class Cliente(models.Model):
    """
    Modelo para armazenar informações dos clientes
    Útil para registrar vendas e saídas de estoque
    """
    nome = models.CharField(
        max_length=255,
        verbose_name="Nome",
        help_text="Nome completo do cliente"
    )
    documento = models.CharField(
        max_length=20, 
        unique=True,
        blank=True, 
        null=True,
        verbose_name="Documento",
        help_text="CPF ou CNPJ do cliente"
    )
    telefone = models.CharField(
        max_length=20,
        blank=True, 
        null=True,
        verbose_name="Telefone",
        help_text="Telefone de contato"
    )
    email = models.EmailField(
        max_length=100,
        blank=True, 
        null=True,
        verbose_name="E-mail",
        help_text="E-mail de contato"
    )
    endereco = models.TextField(
        blank=True, 
        null=True,
        verbose_name="Endereço",
        help_text="Endereço completo"
    )
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class MovimentacaoEstoque(models.Model):
    """
    Modelo para registrar todas as movimentações de estoque
    Inclui entradas, saídas e ajustes de estoque
    """
    TIPO_MOVIMENTACAO_CHOICES = [
        ('ENTRADA', 'Entrada'),
        ('SAIDA', 'Saída'),
        ('AJUSTE_POSITIVO', 'Ajuste Positivo'),
        ('AJUSTE_NEGATIVO', 'Ajuste Negativo'),
    ]
    
    produto = models.ForeignKey(
        Produto, 
        on_delete=models.PROTECT,
        verbose_name="Produto",
        help_text="Produto movimentado"
    )
    tipo_movimentacao = models.CharField(
        max_length=20,
        choices=TIPO_MOVIMENTACAO_CHOICES,
        verbose_name="Tipo de Movimentação",
        help_text="Tipo da movimentação de estoque"
    )
    quantidade = models.IntegerField(
        verbose_name="Quantidade",
        help_text="Quantidade movimentada"
    )
    data_movimentacao = models.DateTimeField(
        default=timezone.now,
        verbose_name="Data da Movimentação",
        help_text="Data e hora da movimentação"
    )
    valor_unitario = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        blank=True, 
        null=True,
        validators=[MinValueValidator(0)],
        verbose_name="Valor Unitário",
        help_text="Custo na entrada ou preço na saída"
    )
    observacao = models.TextField(
        blank=True, 
        null=True,
        verbose_name="Observação",
        help_text="Observações sobre a movimentação"
    )
    referencia_origem = models.CharField(
        max_length=100,
        blank=True, 
        null=True,
        verbose_name="Referência de Origem",
        help_text="Número da nota fiscal, ID da venda, etc."
    )
    fornecedor = models.ForeignKey(
        Fornecedor, 
        on_delete=models.SET_NULL,
        blank=True, 
        null=True,
        verbose_name="Fornecedor",
        help_text="Fornecedor (para entradas)"
    )
    cliente = models.ForeignKey(
        Cliente, 
        on_delete=models.SET_NULL,
        blank=True, 
        null=True,
        verbose_name="Cliente",
        help_text="Cliente (para saídas)"
    )
    
    class Meta:
        verbose_name = "Movimentação de Estoque"
        verbose_name_plural = "Movimentações de Estoque"
        ordering = ['-data_movimentacao']
    
    def __str__(self):
        return f"{self.produto.nome_produto} - {self.get_tipo_movimentacao_display()} - {self.quantidade}"
    
    def save(self, *args, **kwargs):
        """
        Sobrescreve o método save para atualizar automaticamente o estoque
        """
        super().save(*args, **kwargs)
        
        # Atualiza o estoque do produto baseado no tipo de movimentação
        if self.tipo_movimentacao in ['ENTRADA', 'AJUSTE_POSITIVO']:
            self.produto.estoque_atual += self.quantidade
        elif self.tipo_movimentacao in ['SAIDA', 'AJUSTE_NEGATIVO']:
            self.produto.estoque_atual -= self.quantidade
        
        # Garante que o estoque não fique negativo
        if self.produto.estoque_atual < 0:
            self.produto.estoque_atual = 0
        
        self.produto.save()