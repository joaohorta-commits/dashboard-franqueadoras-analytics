#!/bin/bash

# Script Automatizado: Deploy GitHub + Streamlit Cloud
# Execute: chmod +x deploy-github.sh && ./deploy-github.sh

echo "🚀 Deploy Automatizado - Dashboard Franqueadoras Analytics"
echo "========================================================"

# Verificar se git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Git não encontrado. Instale o Git primeiro:"
    echo "   macOS: brew install git"
    echo "   Windows: https://git-scm.com/download/win"
    exit 1
fi

# Verificar se estamos na pasta correta
if [ ! -f "app.py" ]; then
    echo "❌ Arquivo app.py não encontrado. Execute este script na pasta do projeto."
    exit 1
fi

echo "✅ Arquivos do projeto encontrados"

# Verificar se já é um repositório git
if [ ! -d ".git" ]; then
    echo "📁 Inicializando repositório Git..."
    git init
    git add .
    git commit -m "Initial commit - Dashboard Franqueadoras Analytics com autenticação"
fi

echo ""
echo "🔐 Sistema de autenticação configurado!"
echo "   Senha atual: franqueadoras2024"
echo "   Para alterar: edite a linha 22 no app.py"
echo ""

# Solicitar informações do usuário
read -p "Digite seu nome de usuário do GitHub: " github_user
read -p "Digite o nome do repositório (ou pressione Enter para 'dashboard-franqueadoras-analytics'): " repo_name

# Usar nome padrão se não fornecido
if [ -z "$repo_name" ]; then
    repo_name="dashboard-franqueadoras-analytics"
fi

echo ""
echo "📋 Resumo da configuração:"
echo "   Usuário GitHub: $github_user"
echo "   Repositório: $repo_name"
echo "   URL: https://github.com/$github_user/$repo_name"
echo ""

read -p "Confirma? (y/n): " confirm

if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
    echo "❌ Operação cancelada"
    exit 1
fi

# Configurar repositório remoto
echo "🔗 Configurando repositório remoto..."
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$github_user/$repo_name.git"
git branch -M main

# Enviar para o GitHub
echo "📤 Enviando código para o GitHub..."
if git push -u origin main; then
    echo "✅ Código enviado com sucesso!"
else
    echo "❌ Erro ao enviar código. Possíveis causas:"
    echo "   1. Repositório não existe no GitHub"
    echo "   2. Nome de usuário incorreto"
    echo "   3. Problemas de autenticação"
    echo ""
    echo "📝 Para resolver:"
    echo "   1. Crie o repositório em: https://github.com/new"
    echo "   2. Nome: $repo_name"
    echo "   3. Marque como 'Public'"
    echo "   4. Execute este script novamente"
    exit 1
fi

echo ""
echo "🎉 Deploy no GitHub concluído!"
echo ""
echo "📋 Próximos passos:"
echo "   1. Acesse: https://share.streamlit.io"
echo "   2. Clique 'Sign in with GitHub'"
echo "   3. Clique 'New app'"
echo "   4. Repository: $github_user/$repo_name"
echo "   5. Branch: main"
echo "   6. Main file path: app.py"
echo "   7. Clique 'Deploy!'"
echo ""
echo "🔐 Senha para acessar: franqueadoras2024"
echo ""
echo "📊 Após o deploy, seu dashboard estará disponível em:"
echo "   https://$repo_name.streamlit.app"
echo ""
echo "🔄 Para atualizações futuras:"
echo "   git add ."
echo "   git commit -m 'Descrição da mudança'"
echo "   git push"
echo ""
echo "✨ Deploy preparado com sucesso!"
