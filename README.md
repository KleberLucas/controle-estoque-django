# Sistema de Controle de Estoque

Sistema completo de controle de estoque desenvolvido em Django com interface moderna e responsiva.

## 🚀 Funcionalidades

### ✅ Implementado
- **Sistema de Autenticação**: Login/logout seguro
- **Dashboard**: Página principal com estatísticas e resumos
- **CRUD Completo** para todos os módulos:
  - **Produtos**: Gestão completa de produtos com imagens
  - **Fornecedores**: Cadastro e gestão de fornecedores
  - **Clientes**: Cadastro e gestão de clientes
  - **Categorias**: Organização de produtos por categoria
  - **Unidades de Medida**: Gestão de unidades (KG, UN, etc.)
  - **Movimentações**: Controle de entradas e saídas de estoque

### 🎨 Interface
- **Menu Lateral Responsivo**: Navegação intuitiva
- **Design Moderno**: Interface limpa e profissional
- **Bootstrap 5**: Framework CSS responsivo
- **Ícones**: Bootstrap Icons para melhor UX

### 📊 Recursos Avançados
- **Busca e Filtros**: Em todas as listagens
- **Paginação**: Para grandes volumes de dados
- **Validações**: Formulários com validação completa
- **Mensagens**: Sistema de notificações
- **Responsivo**: Funciona em desktop, tablet e mobile

## 🛠️ Tecnologias Utilizadas

- **Django 5.2.6**: Framework web Python
- **SQLite**: Banco de dados (padrão)
- **Bootstrap 5**: Interface responsiva
- **Pillow**: Processamento de imagens
- **Python 3.11+**: Linguagem de programação

## 📋 Pré-requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Instalação e Configuração

### 1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd controle-estoque
```

### 2. Crie um ambiente virtual
```bash
python -m venv venv
```

### 3. Ative o ambiente virtual
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instale as dependências
```bash
pip install -r requirements.txt
```

### 5. Execute as migrações
```bash
python manage.py migrate
```

### 6. Crie um superusuário
```bash
python manage.py createsuperuser
```

### 7. Execute o servidor
```bash
python manage.py runserver
```

### 8. Acesse o sistema
Abra seu navegador e acesse: `http://127.0.0.1:8000`

## 👤 Credenciais Padrão

- **Usuário**: admin
- **Senha**: admin123

## 📁 Estrutura do Projeto

```
controle_estoque/
├── app_estoque/                 # App principal
│   ├── models.py               # Modelos do banco de dados
│   ├── views.py                # Views principais
│   ├── views_crud.py           # Views de CRUD
│   ├── views_produtos.py       # Views de produtos
│   ├── forms.py                # Formulários
│   ├── urls.py                 # URLs do app
│   └── templates/              # Templates HTML
│       └── app_estoque/
│           ├── base.html       # Template base
│           ├── login.html      # Página de login
│           ├── dashboard.html  # Dashboard
│           └── ...              # Outros templates
├── controle_estoque/           # Configurações do projeto
│   ├── settings.py            # Configurações
│   └── urls.py                # URLs principais
├── static/                     # Arquivos estáticos
├── media/                      # Arquivos de mídia
├── requirements.txt            # Dependências
└── manage.py                  # Script de gerenciamento
```

## 🗄️ Modelos do Banco de Dados

### Principais Entidades:
- **UnidadeMedida**: Unidades de medida (KG, UN, etc.)
- **Categoria**: Categorias de produtos
- **Fornecedor**: Dados dos fornecedores
- **Produto**: Produtos do estoque
- **Cliente**: Clientes do sistema
- **MovimentacaoEstoque**: Histórico de movimentações
- **ImagemProduto**: Imagens dos produtos

## 🔧 Configurações Importantes

### Settings.py
- **LANGUAGE_CODE**: 'pt-br' (Português brasileiro)
- **TIME_ZONE**: 'America/Sao_Paulo' (Fuso horário do Brasil)
- **MEDIA_URL**: '/media/' (URL para arquivos de mídia)
- **STATIC_URL**: 'static/' (URL para arquivos estáticos)

## 📱 Responsividade

O sistema é totalmente responsivo e funciona perfeitamente em:
- **Desktop**: Interface completa com sidebar
- **Tablet**: Layout adaptado
- **Mobile**: Menu colapsável

## 🎨 Personalização

### Cores e Estilos
Os estilos estão definidos no template `base.html` e podem ser facilmente personalizados:
- Cores do gradiente principal
- Cores dos cards e botões
- Tamanhos e espaçamentos

### Funcionalidades Extras
- **Busca**: Implementada em todas as listagens
- **Filtros**: Por categoria, status de estoque, etc.
- **Paginação**: Para melhor performance
- **Validações**: Formulários com validação completa

## 🚀 Deploy

Para produção, considere:
1. Configurar um banco de dados mais robusto (PostgreSQL, MySQL)
2. Configurar arquivos estáticos com WhiteNoise ou CDN
3. Configurar variáveis de ambiente para secrets
4. Usar um servidor web como Gunicorn + Nginx


## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

---

