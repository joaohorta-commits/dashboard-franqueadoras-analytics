# Deploy do Dashboard Franqueadoras Analytics

## 🚀 Opções de Deploy

### 1. **Streamlit Cloud (RECOMENDADO - Gratuito)**

#### Passo a passo:
1. **Criar conta no GitHub** (se não tiver):
   - Acesse: https://github.com
   - Crie uma conta gratuita

2. **Criar repositório**:
   - Clique em "New repository"
   - Nome: `dashboard-franqueadoras-analytics`
   - Marque "Public" (necessário para Streamlit Cloud gratuito)
   - Clique "Create repository"

3. **Upload dos arquivos**:
   ```bash
   # No terminal, navegue até a pasta do projeto
   cd /Users/joaocastrohorta
   
   # Inicialize git (se não foi feito)
   git init
   
   # Adicione todos os arquivos
   git add .
   
   # Commit inicial
   git commit -m "Initial commit - Dashboard Franqueadoras Analytics"
   
   # Conecte com o repositório GitHub (substitua SEU_USUARIO)
   git remote add origin https://github.com/SEU_USUARIO/dashboard-franqueadoras-analytics.git
   
   # Envie para o GitHub
   git push -u origin main
   ```

4. **Deploy no Streamlit Cloud**:
   - Acesse: https://share.streamlit.io
   - Clique "Sign in with GitHub"
   - Clique "New app"
   - Repository: `SEU_USUARIO/dashboard-franqueadoras-analytics`
   - Branch: `main`
   - Main file path: `app.py`
   - Clique "Deploy!"

**✅ Vantagens**: Gratuito, fácil, automático, HTTPS, domínio próprio

---

### 2. **Heroku (Pago)**

#### Passo a passo:
1. **Instalar Heroku CLI**:
   ```bash
   # macOS
   brew install heroku/brew/heroku
   
   # Ou baixe em: https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login e deploy**:
   ```bash
   # Login no Heroku
   heroku login
   
   # Criar app
   heroku create dashboard-franqueadoras-analytics
   
   # Deploy
   git push heroku main
   ```

**✅ Vantagens**: Confiável, escalável, domínio próprio
**❌ Desvantagens**: Pago ($7/mês mínimo)

---

### 3. **Railway (Freemium)**

#### Passo a passo:
1. **Acesse**: https://railway.app
2. **Conecte GitHub** e selecione o repositório
3. **Deploy automático** - Railway detecta automaticamente que é Streamlit

**✅ Vantagens**: Fácil, freemium, boa performance
**❌ Desvantagens**: Limite de uso gratuito

---

### 4. **Render (Freemium)**

#### Passo a passo:
1. **Acesse**: https://render.com
2. **Conecte GitHub** e selecione o repositório
3. **Configure**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

**✅ Vantagens**: Fácil, freemium, boa documentação

---

### 5. **Servidor Interno da Empresa**

#### Opção A: Docker
```bash
# Criar Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
EOF

# Build e run
docker build -t dashboard-franqueadoras .
docker run -p 8501:8501 dashboard-franqueadoras
```

#### Opção B: Servidor Linux
```bash
# Instalar dependências
sudo apt update
sudo apt install python3 python3-pip nginx

# Instalar Streamlit
pip3 install -r requirements.txt

# Executar
streamlit run app.py --server.port=8501 --server.address=0.0.0.0
```

---

## 🔧 Configurações Importantes

### Para Deploy em Nuvem:
1. **Arquivo de dados**: Você precisará hospedar o Excel em um local acessível
2. **Opções**:
   - Upload para GitHub (público)
   - Google Drive com link público
   - AWS S3
   - Servidor interno da empresa

### Modificar app.py para dados remotos:
```python
# Substituir caminho local por URL
df_negativacoes = pd.read_excel('https://raw.githubusercontent.com/SEU_USUARIO/dashboard-franqueadoras-analytics/main/dados.xlsx', 
                               sheet_name='base negativações')
```

---

## 📊 Recomendação Final

**Para sua empresa, recomendo:**

1. **Streamlit Cloud** (gratuito) - Para teste rápido
2. **Servidor interno** - Para dados sensíveis
3. **Heroku** - Para produção profissional

### Próximos Passos:
1. Escolha uma opção
2. Siga o passo a passo
3. Configure acesso aos dados
4. Compartilhe o link com sua equipe

Qual opção você prefere que eu detalhe mais?
