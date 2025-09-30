from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import ValidationError
from .models import (
    UnidadeMedida, Categoria, Fornecedor, Produto, 
    Cliente, MovimentacaoEstoque, ImagemProduto
)


class LoginForm(AuthenticationForm):
    """
    Formulário personalizado para login
    Estende o AuthenticationForm padrão do Django para customização
    """
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nome de usuário',
            'required': True
        }),
        label='Nome de Usuário'
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Senha',
            'required': True
        }),
        label='Senha'
    )


class UnidadeMedidaForm(forms.ModelForm):
    """
    Formulário para criação e edição de Unidades de Medida
    Utilizado no CRUD de unidades de medida
    """
    class Meta:
        model = UnidadeMedida
        fields = ['nome_unidade', 'sigla']
        widgets = {
            'nome_unidade': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Quilograma',
                'required': True
            }),
            'sigla': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: KG',
                'required': True,
                'maxlength': 10
            })
        }
        labels = {
            'nome_unidade': 'Nome da Unidade',
            'sigla': 'Sigla'
        }
    
    def clean_sigla(self):
        """
        Validação personalizada para a sigla
        Converte para maiúsculas e verifica se já existe
        """
        sigla = self.cleaned_data.get('sigla')
        if sigla:
            sigla = sigla.upper().strip()
            # Verifica se já existe uma unidade com esta sigla
            if UnidadeMedida.objects.filter(sigla=sigla).exclude(pk=self.instance.pk).exists():
                raise ValidationError('Já existe uma unidade de medida com esta sigla.')
        return sigla


class CategoriaForm(forms.ModelForm):
    """
    Formulário para criação e edição de Categorias
    Utilizado no CRUD de categorias de produtos
    """
    class Meta:
        model = Categoria
        fields = ['nome_categoria', 'descricao']
        widgets = {
            'nome_categoria': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Eletrônicos',
                'required': True
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição da categoria (opcional)',
                'rows': 3
            })
        }
        labels = {
            'nome_categoria': 'Nome da Categoria',
            'descricao': 'Descrição'
        }


class FornecedorForm(forms.ModelForm):
    """
    Formulário para criação e edição de Fornecedores
    Inclui validações para CNPJ e campos únicos
    """
    class Meta:
        model = Fornecedor
        fields = [
            'nome_fantasia', 'razao_social', 'cnpj', 
            'telefone', 'email', 'endereco'
        ]
        widgets = {
            'nome_fantasia': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome comercial da empresa',
                'required': True
            }),
            'razao_social': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Razão social da empresa'
            }),
            'cnpj': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '00.000.000/0000-00'
            }),
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '(11) 99999-9999'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'contato@empresa.com'
            }),
            'endereco': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Endereço completo',
                'rows': 3
            })
        }
        labels = {
            'nome_fantasia': 'Nome Fantasia',
            'razao_social': 'Razão Social',
            'cnpj': 'CNPJ',
            'telefone': 'Telefone',
            'email': 'E-mail',
            'endereco': 'Endereço'
        }
    
    def clean_cnpj(self):
        """
        Validação do CNPJ
        Remove formatação e verifica se já existe
        """
        cnpj = self.cleaned_data.get('cnpj')
        if cnpj:
            # Remove formatação do CNPJ
            cnpj = ''.join(filter(str.isdigit, cnpj))
            # Verifica se já existe um fornecedor com este CNPJ
            if Fornecedor.objects.filter(cnpj=cnpj).exclude(pk=self.instance.pk).exists():
                raise ValidationError('Já existe um fornecedor com este CNPJ.')
        return cnpj


class ProdutoForm(forms.ModelForm):
    """
    Formulário para criação e edição de Produtos
    Inclui validações para SKU único e preços
    """
    class Meta:
        model = Produto
        fields = [
            'nome_produto', 'sku', 'descricao', 'categoria',
            'fornecedor_principal', 'unidade', 'preco_custo',
            'preco_venda', 'estoque_atual', 'estoque_minimo', 'ativo'
        ]
        widgets = {
            'nome_produto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do produto',
                'required': True
            }),
            'sku': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Código único do produto',
                'required': True
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição do produto',
                'rows': 3
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'fornecedor_principal': forms.Select(attrs={
                'class': 'form-control'
            }),
            'unidade': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'preco_custo': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
            'preco_venda': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0',
                'required': True
            }),
            'estoque_atual': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0'
            }),
            'estoque_minimo': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0'
            }),
            'ativo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'nome_produto': 'Nome do Produto',
            'sku': 'SKU',
            'descricao': 'Descrição',
            'categoria': 'Categoria',
            'fornecedor_principal': 'Fornecedor Principal',
            'unidade': 'Unidade de Medida',
            'preco_custo': 'Preço de Custo',
            'preco_venda': 'Preço de Venda',
            'estoque_atual': 'Estoque Atual',
            'estoque_minimo': 'Estoque Mínimo',
            'ativo': 'Ativo'
        }
    
    def clean_sku(self):
        """
        Validação do SKU
        Converte para maiúsculas e verifica se já existe
        """
        sku = self.cleaned_data.get('sku')
        if sku:
            sku = sku.upper().strip()
            # Verifica se já existe um produto com este SKU
            if Produto.objects.filter(sku=sku).exclude(pk=self.instance.pk).exists():
                raise ValidationError('Já existe um produto com este SKU.')
        return sku
    
    def clean(self):
        """
        Validação cruzada dos campos
        Verifica se o preço de venda é maior que o de custo
        """
        cleaned_data = super().clean()
        preco_custo = cleaned_data.get('preco_custo')
        preco_venda = cleaned_data.get('preco_venda')
        
        if preco_custo and preco_venda and preco_custo > preco_venda:
            raise ValidationError('O preço de venda deve ser maior ou igual ao preço de custo.')
        
        return cleaned_data


class ClienteForm(forms.ModelForm):
    """
    Formulário para criação e edição de Clientes
    Utilizado no CRUD de clientes
    """
    class Meta:
        model = Cliente
        fields = ['nome', 'documento', 'telefone', 'email', 'endereco']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome completo do cliente',
                'required': True
            }),
            'documento': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'CPF ou CNPJ'
            }),
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '(11) 99999-9999'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'cliente@email.com'
            }),
            'endereco': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Endereço completo',
                'rows': 3
            })
        }
        labels = {
            'nome': 'Nome',
            'documento': 'Documento',
            'telefone': 'Telefone',
            'email': 'E-mail',
            'endereco': 'Endereço'
        }
    
    def clean_documento(self):
        """
        Validação do documento
        Remove formatação e verifica se já existe
        """
        documento = self.cleaned_data.get('documento')
        if documento:
            # Remove formatação do documento
            documento = ''.join(filter(str.isdigit, documento))
            # Verifica se já existe um cliente com este documento
            if Cliente.objects.filter(documento=documento).exclude(pk=self.instance.pk).exists():
                raise ValidationError('Já existe um cliente com este documento.')
        return documento


class MovimentacaoEstoqueForm(forms.ModelForm):
    """
    Formulário para criação de Movimentações de Estoque
    Inclui lógica para diferentes tipos de movimentação
    """
    class Meta:
        model = MovimentacaoEstoque
        fields = [
            'produto', 'tipo_movimentacao', 'quantidade',
            'valor_unitario', 'observacao', 'referencia_origem',
            'fornecedor', 'cliente'
        ]
        widgets = {
            'produto': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'tipo_movimentacao': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'quantidade': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'required': True
            }),
            'valor_unitario': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
            'observacao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Observações sobre a movimentação',
                'rows': 3
            }),
            'referencia_origem': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Nota Fiscal 123'
            }),
            'fornecedor': forms.Select(attrs={
                'class': 'form-control'
            }),
            'cliente': forms.Select(attrs={
                'class': 'form-control'
            })
        }
        labels = {
            'produto': 'Produto',
            'tipo_movimentacao': 'Tipo de Movimentação',
            'quantidade': 'Quantidade',
            'valor_unitario': 'Valor Unitário',
            'observacao': 'Observação',
            'referencia_origem': 'Referência de Origem',
            'fornecedor': 'Fornecedor',
            'cliente': 'Cliente'
        }
    
    def __init__(self, *args, **kwargs):
        """
        Personaliza o formulário baseado no tipo de movimentação
        Mostra/oculta campos conforme necessário
        """
        super().__init__(*args, **kwargs)
        
        # Adiciona classes CSS para campos condicionais
        self.fields['fornecedor'].widget.attrs['class'] += ' fornecedor-field'
        self.fields['cliente'].widget.attrs['class'] += ' cliente-field'
    
    def clean(self):
        """
        Validação cruzada dos campos
        Verifica se fornecedor/cliente são obrigatórios conforme o tipo
        """
        cleaned_data = super().clean()
        tipo_movimentacao = cleaned_data.get('tipo_movimentacao')
        fornecedor = cleaned_data.get('fornecedor')
        cliente = cleaned_data.get('cliente')
        
        # Para entradas, fornecedor é recomendado
        if tipo_movimentacao == 'ENTRADA' and not fornecedor:
            self.add_error('fornecedor', 'Fornecedor é recomendado para entradas.')
        
        # Para saídas, cliente é recomendado
        if tipo_movimentacao == 'SAIDA' and not cliente:
            self.add_error('cliente', 'Cliente é recomendado para saídas.')
        
        return cleaned_data


class ImagemProdutoForm(forms.ModelForm):
    """
    Formulário para upload de imagens de produtos
    Permite múltiplas imagens por produto
    """
    class Meta:
        model = ImagemProduto
        fields = ['produto', 'nome_arquivo', 'caminho_arquivo', 'mime_type', 'e_principal']
        widgets = {
            'produto': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'nome_arquivo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do arquivo',
                'required': True
            }),
            'caminho_arquivo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Caminho do arquivo',
                'required': True
            }),
            'mime_type': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: image/jpeg'
            }),
            'e_principal': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'produto': 'Produto',
            'nome_arquivo': 'Nome do Arquivo',
            'caminho_arquivo': 'Caminho do Arquivo',
            'mime_type': 'Tipo MIME',
            'e_principal': 'Imagem Principal'
        }


class BuscaForm(forms.Form):
    """
    Formulário genérico para busca
    Utilizado em várias páginas de listagem
    """
    busca = forms.CharField(
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite para buscar...',
            'id': 'busca-input'
        }),
        label='Buscar'
    )
    
    def __init__(self, *args, **kwargs):
        """
        Personaliza o formulário de busca
        Pode ser customizado para diferentes contextos
        """
        super().__init__(*args, **kwargs)
        # Remove o label se não for necessário
        self.fields['busca'].label = ''
