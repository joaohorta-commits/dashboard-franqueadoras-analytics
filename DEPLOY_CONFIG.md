# Configuração para Deploy - Dashboard Franqueadoras Analytics

## 🔧 Modificações Necessárias para Deploy

### 1. **Para dados locais (servidor interno)**
Mantenha o código atual - funciona perfeitamente.

### 2. **Para dados remotos (nuvem)**
Substitua a função `load_data()` no `app.py`:

```python
@st.cache_data
def load_data():
    """Carrega e processa os dados das planilhas Excel"""
    try:
        # OPÇÃO 1: Google Drive (recomendado)
        # 1. Faça upload do Excel para Google Drive
        # 2. Compartilhe como "Qualquer pessoa com o link"
        # 3. Copie o ID do arquivo da URL
        file_id = "SEU_FILE_ID_AQUI"
        url = f"https://drive.google.com/uc?export=download&id={file_id}"
        
        # OPÇÃO 2: GitHub (arquivo público)
        # url = "https://raw.githubusercontent.com/SEU_USUARIO/dashboard-franqueadoras-analytics/main/dados.xlsx"
        
        # OPÇÃO 3: AWS S3
        # url = "https://seu-bucket.s3.amazonaws.com/dados.xlsx"
        
        # Carregar dados das abas
        df_negativacoes = pd.read_excel(url, sheet_name='base negativações')
        df_protestos = pd.read_excel(url, sheet_name='base protestos')
        
        # Resto do código permanece igual...
        df_negativacoes['Data da inserção'] = pd.to_datetime(df_negativacoes['Data da inserção'], errors='coerce')
        df_negativacoes['mes_ano_insercao'] = df_negativacoes['Data da inserção'].dt.to_period('M')
        
        df_protestos['Inclusão'] = pd.to_datetime(df_protestos['Inclusão'], errors='coerce')
        df_protestos['mes_ano_inclusao'] = df_protestos['Inclusão'].dt.to_period('M')
        
        # Agrupar Petland e Dra. Mei
        df_negativacoes['Franqueadora_Agrupada'] = df_negativacoes['Franqueadora'].replace({
            'Petland': 'Petland & Dra. Mei',
            'Dra Mei': 'Petland & Dra. Mei'
        })
        
        df_protestos['Franqueadora_Agrupada'] = df_protestos['Franqueadora'].replace({
            'Petland': 'Petland & Dra. Mei',
            'Dra Mei': 'Petland & Dra. Mei'
        })
        
        return df_negativacoes, df_protestos
    
    except Exception as e:
        st.error(f"Erro ao carregar dados: {str(e)}")
        return None, None
```

### 3. **Configuração de Segurança**

Para dados sensíveis, adicione autenticação:

```python
# Adicionar no início do app.py
import streamlit_authenticator as stauth

# Configurar usuários
usernames = ["admin", "usuario1", "usuario2"]
passwords = ["senha123", "senha456", "senha789"]
hashed_passwords = stauth.Hasher(passwords).generate()

authenticator = stauth.Authenticate(
    usernames,
    usernames,
    hashed_passwords,
    'dashboard_cookie',
    'dashboard_key',
    cookie_expiry_days=30
)

# Adicionar antes do main()
name, authentication_status, username = authenticator.login('Login', 'main')

if authentication_status == False:
    st.error('Username/password is incorrect')
elif authentication_status == None:
    st.warning('Please enter your username and password')
else:
    # Código principal aqui
    main()
```

## 📋 Checklist de Deploy

### Antes do Deploy:
- [ ] Testar localmente
- [ ] Verificar se todos os arquivos estão no repositório
- [ ] Configurar acesso aos dados
- [ ] Definir usuários e senhas (se necessário)

### Após o Deploy:
- [ ] Testar o dashboard online
- [ ] Verificar se os dados carregam corretamente
- [ ] Testar todos os gráficos e funcionalidades
- [ ] Compartilhar link com a equipe
- [ ] Configurar monitoramento (opcional)

## 🚨 Importante

1. **Dados Sensíveis**: Nunca coloque dados sensíveis em repositórios públicos
2. **Backup**: Sempre mantenha backup dos dados
3. **Monitoramento**: Configure alertas para falhas
4. **Atualizações**: Mantenha o dashboard atualizado com novos dados

## 📞 Suporte

Se precisar de ajuda com o deploy, consulte:
- Documentação do Streamlit Cloud: https://docs.streamlit.io/streamlit-community-cloud
- Documentação do Heroku: https://devcenter.heroku.com/
- Documentação do Railway: https://docs.railway.app/
