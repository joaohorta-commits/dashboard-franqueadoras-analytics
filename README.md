# Dashboard Franqueadoras Analytics

Dashboard interativo para análise de dados de negativações e protestos por franqueadora, desenvolvido com Streamlit e Plotly.

## 🔐 Acesso ao Dashboard

**Senha atual:** `franqueadoras2024`

### Para alterar a senha:
1. Edite a linha 22 no arquivo `app.py`
2. Substitua `"franqueadoras2024"` pela nova senha
3. Reinicie a aplicação

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.8 ou superior
- Arquivo Excel "Copy - Report franqueadoras.xlsx" no diretório Downloads

### Instalação
1. Clone ou baixe os arquivos do projeto
2. Instale as dependências:
```bash
pip install -r requirements.txt
```

### Execução
1. Certifique-se de que o arquivo Excel está em `/Users/joaocastrohorta/Downloads/Copy - Report franqueadoras.xlsx`
2. Execute a aplicação:
```bash
streamlit run app.py
```
3. Acesse `http://localhost:8501` no seu navegador
4. **Digite a senha:** `franqueadoras2024`

## 📊 Funcionalidades

### Gráficos Disponíveis

#### 1. Negativações Realizadas por Mês
- **Volume Total**: Quantidade total de negativações inseridas
- **Ainda Negativados**: Clientes que permanecem com status "Negativado"
- **Percentual**: Razão entre ainda negativados e volume total (linha com eixo Y secundário)

#### 2. Volume de Protestos por Status
- **Protestados**: Registros com status "Protestado"
- **Em via de serem protestados**: Registros com status "Solicitado protesto", "Apontado" ou "Enviado à anuência"
- Valores totais exibidos sobre as barras

#### 3. Novos Franqueados Negativados
- Tabela interativa com franqueados que tiveram primeira negativação no período
- **Números clicáveis**: Clique no número de novos franqueados para ver detalhes
- Mostra quantidade de novos franqueados e total de cobranças negativadas por mês
- **Detalhes expandíveis**: Lista completa dos franqueados com quantidade de cobranças por mês
- Título dinâmico com mês atual de levantamento

### Franqueadoras Incluídas
- Subway
- Dominos
- Petland & Dra. Mei (agrupadas)
- Ex-Touro
- Home Sushi Home
- O Burguês
- O Fornês
- Sahur
- Seu Vidal

## 🎨 Paleta de Cores
- **Primária**: #236666 (azul escuro)
- **Secundária**: #2d6bff (azul claro)
- **Clara**: #d3ffd3 (verde claro)
- **Escura**: #0b1c0f (verde escuro)

## 📁 Estrutura do Projeto
```
├── app.py                 # Aplicação principal
├── requirements.txt      # Dependências Python
└── README.md             # Este arquivo
```

## 🔧 Tecnologias Utilizadas
- **Streamlit**: Framework web para aplicações de dados
- **Plotly**: Biblioteca para gráficos interativos
- **Pandas**: Manipulação e análise de dados
- **OpenPyXL**: Leitura de arquivos Excel

## 📝 Notas Técnicas
- Dados são carregados com cache para melhor performance
- Registros com datas inválidas (NaT) são excluídos dos gráficos de protestos
- Gráficos são totalmente interativos (zoom, pan, hover)
- Interface responsiva e otimizada para diferentes tamanhos de tela