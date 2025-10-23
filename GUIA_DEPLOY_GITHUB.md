# 🚀 Guia Completo: Deploy no GitHub + Streamlit Cloud

## 📋 Pré-requisitos
- Conta no GitHub (gratuita)
- Git instalado no seu computador
- Dashboard funcionando localmente

## 🔐 Senha Configurada
**Senha atual:** `franqueadoras2024`
**Para alterar:** Edite a linha 22 no arquivo `app.py`

---

## 📝 Passo a Passo Completo

### **PASSO 1: Criar Conta no GitHub**

1. **Acesse:** https://github.com
2. **Clique:** "Sign up" (se não tiver conta)
3. **Preencha:** Email, senha, nome de usuário
4. **Verifique:** Email (obrigatório)

### **PASSO 2: Criar Repositório**

1. **Acesse:** https://github.com/new
2. **Nome do repositório:** `dashboard-franqueadoras-analytics`
3. **Descrição:** `Dashboard de análise de negativações e protestos por franqueadora`
4. **Visibilidade:** ✅ **Public** (necessário para Streamlit Cloud gratuito)
5. **Marque:** ✅ "Add a README file"
6. **Clique:** "Create repository"

### **PASSO 3: Preparar Arquivos Localmente**

```bash
# 1. Navegar para a pasta do projeto
cd /Users/joaocastrohorta

# 2. Inicializar Git (se não foi feito)
git init

# 3. Adicionar todos os arquivos
git add .

# 4. Fazer commit inicial
git commit -m "Initial commit - Dashboard Franqueadoras Analytics com autenticação"

# 5. Conectar com o repositório GitHub (substitua SEU_USUARIO)
git remote add origin https://github.com/SEU_USUARIO/dashboard-franqueadoras-analytics.git

# 6. Renomear branch para main
git branch -M main

# 7. Enviar para o GitHub
git push -u origin main
```

### **PASSO 4: Deploy no Streamlit Cloud**

1. **Acesse:** https://share.streamlit.io
2. **Clique:** "Sign in with GitHub"
3. **Autorize** o Streamlit Cloud
4. **Clique:** "New app"
5. **Preencha:**
   - **Repository:** `SEU_USUARIO/dashboard-franqueadoras-analytics`
   - **Branch:** `main`
   - **Main file path:** `app.py`
6. **Clique:** "Deploy!"

### **PASSO 5: Configurar Dados (IMPORTANTE)**

#### **Opção A: Upload do Excel para GitHub**
```bash
# 1. Copie o arquivo Excel para a pasta do projeto
cp "/Users/joaocastrohorta/Downloads/Copy - Report franqueadoras.xlsx" .

# 2. Adicione ao Git
git add "Copy - Report franqueadoras.xlsx"
git commit -m "Adicionar dados Excel"
git push
```

#### **Opção B: Google Drive (Recomendado)**
1. **Faça upload** do Excel para Google Drive
2. **Compartilhe** como "Qualquer pessoa com o link"
3. **Copie o ID** da URL (ex: `1ABC123DEF456GHI789`)
4. **Modifique** o `app.py`:

```python
# Substitua a função load_data() por:
@st.cache_data
def load_data():
    try:
        # URL do Google Drive (substitua SEU_FILE_ID)
        file_id = "SEU_FILE_ID_AQUI"
        url = f"https://drive.google.com/uc?export=download&id={file_id}"
        
        df_negativacoes = pd.read_excel(url, sheet_name='base negativações')
        df_protestos = pd.read_excel(url, sheet_name='base protestos')
        
        # Resto do código permanece igual...
        return df_negativacoes, df_protestos
    except Exception as e:
        st.error(f"Erro ao carregar dados: {str(e)}")
        return None, None
```

### **PASSO 6: Testar o Deploy**

1. **Aguarde** 2-3 minutos para o deploy
2. **Acesse** a URL fornecida pelo Streamlit Cloud
3. **Teste** a senha: `franqueadoras2024`
4. **Verifique** se todos os gráficos carregam

---

## 🔧 Comandos Úteis

### **Atualizar o Dashboard:**
```bash
# Após fazer mudanças no código
git add .
git commit -m "Descrição da mudança"
git push
# O Streamlit Cloud atualiza automaticamente
```

### **Alterar Senha:**
1. **Edite** a linha 22 no `app.py`
2. **Substitua** `"franqueadoras2024"` pela nova senha
3. **Faça commit** e push

### **Adicionar Usuários:**
```python
# Para múltiplas senhas, modifique a função check_password():
def password_entered():
    senhas_validas = ["franqueadoras2024", "senha2", "senha3"]
    if st.session_state["password"] in senhas_validas:
        st.session_state["password_correct"] = True
        del st.session_state["password"]
    else:
        st.session_state["password_correct"] = False
```

---

## 🎯 Resultado Final

Após seguir todos os passos, você terá:

✅ **URL pública** do dashboard  
✅ **Autenticação por senha**  
✅ **Acesso controlado**  
✅ **Atualizações automáticas**  
✅ **Interface responsiva**  

**Exemplo de URL:** `https://dashboard-franqueadoras-analytics.streamlit.app`

---

## 🆘 Solução de Problemas

### **Erro: "Repository not found"**
- Verifique se o repositório é **público**
- Confirme o nome do usuário/repositório

### **Erro: "Failed to load data"**
- Verifique se o arquivo Excel está no repositório
- Ou configure corretamente a URL do Google Drive

### **Erro: "App failed to start"**
- Verifique se o `requirements.txt` está correto
- Confirme se o arquivo principal é `app.py`

### **Dashboard não atualiza**
- Aguarde 2-3 minutos após push
- Verifique se não há erros no código

---

## 📞 Suporte

Se precisar de ajuda:
1. **Verifique** os logs no Streamlit Cloud
2. **Teste** localmente primeiro
3. **Consulte** a documentação: https://docs.streamlit.io/streamlit-community-cloud

**🎉 Pronto! Seu dashboard está online e protegido por senha!**
