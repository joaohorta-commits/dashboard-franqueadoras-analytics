# Configurações do Dashboard Franqueadoras Analytics

## 🔐 Configuração de Senha

### Senha Atual
```
franqueadoras2024
```

### Como Alterar a Senha

#### Opção 1: Editar diretamente no código
1. Abra o arquivo `app.py`
2. Localize a linha 22:
   ```python
   if st.session_state["password"] == "franqueadoras2024":
   ```
3. Substitua `"franqueadoras2024"` pela nova senha
4. Salve o arquivo
5. Reinicie a aplicação

#### Opção 2: Múltiplas senhas
Para permitir múltiplas senhas, substitua a linha 22 por:
```python
senhas_validas = ["franqueadoras2024", "senha2", "senha3"]
if st.session_state["password"] in senhas_validas:
```

#### Opção 3: Senha por usuário
Para senhas diferentes por usuário:
```python
usuarios = {
    "admin": "senha_admin",
    "usuario1": "senha_usuario1",
    "usuario2": "senha_usuario2"
}
if st.session_state["password"] in usuarios.values():
```

## 📊 Configuração de Dados

### Para Deploy Local
- Mantenha o caminho atual no `app.py`
- Certifique-se de que o Excel está na pasta Downloads

### Para Deploy em Nuvem
- Use Google Drive ou GitHub para hospedar o Excel
- Modifique a função `load_data()` conforme instruções em `GUIA_DEPLOY_GITHUB.md`

## 🎨 Personalização

### Cores
As cores estão definidas no dicionário `COLORS` no `app.py`:
```python
COLORS = {
    'primary': '#236666',      # C65 M0 Y0 K60
    'secondary': '#2d6bff',    # C82 M58 Y0 K0
    'light': '#d3ffd3',        # C17 M0 Y17 K0
    'dark': '#0b1c0f'          # C82 M56 Y75 K75
}
```

### Título
Para alterar o título, modifique a linha:
```python
st.title("📊 Dashboard Franqueadoras Analytics")
```

## 🔧 Configurações Avançadas

### Cache de Dados
O cache está configurado para melhor performance:
```python
@st.cache_data
def load_data():
    # Código aqui
```

### Configuração da Página
```python
st.set_page_config(
    page_title="Dashboard Franqueadoras Analytics",
    page_icon="📊",
    layout="wide"
)
```

## 📝 Logs e Debug

### Para ativar logs detalhados:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Para debug de dados:
Adicione no código:
```python
st.write("Debug - Dados carregados:", len(df_negativacoes))
```

## 🚨 Segurança

### Recomendações:
1. **Nunca** commite senhas no Git
2. **Use** variáveis de ambiente para senhas em produção
3. **Configure** HTTPS em produção
4. **Monitore** acessos ao dashboard

### Para produção:
```python
import os
senha = os.getenv("DASHBOARD_PASSWORD", "senha_padrao")
```

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique os logs da aplicação
2. Teste localmente primeiro
3. Consulte a documentação do Streamlit
4. Entre em contato com o administrador
