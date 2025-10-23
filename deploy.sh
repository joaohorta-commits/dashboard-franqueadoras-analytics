#!/bin/bash

# Script de Deploy para Dashboard Franqueadoras Analytics
# Execute: chmod +x deploy.sh && ./deploy.sh

echo "🚀 Dashboard Franqueadoras Analytics - Deploy Script"
echo "=================================================="

# Verificar se git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Git não encontrado. Instale o Git primeiro."
    exit 1
fi

# Verificar se estamos na pasta correta
if [ ! -f "app.py" ]; then
    echo "❌ Arquivo app.py não encontrado. Execute este script na pasta do projeto."
    exit 1
fi

echo "✅ Arquivos do projeto encontrados"

# Inicializar git se necessário
if [ ! -d ".git" ]; then
    echo "📁 Inicializando repositório Git..."
    git init
    git add .
    git commit -m "Initial commit - Dashboard Franqueadoras Analytics"
fi

echo ""
echo "Escolha uma opção de deploy:"
echo "1) Streamlit Cloud (Gratuito - Recomendado)"
echo "2) Heroku (Pago)"
echo "3) Railway (Freemium)"
echo "4) Render (Freemium)"
echo "5) Preparar para servidor interno"
echo ""
read -p "Digite sua escolha (1-5): " choice

case $choice in
    1)
        echo "🌐 Preparando para Streamlit Cloud..."
        echo ""
        echo "Passos manuais necessários:"
        echo "1. Crie um repositório no GitHub: https://github.com/new"
        echo "2. Nome sugerido: dashboard-franqueadoras-analytics"
        echo "3. Marque como 'Public' (necessário para Streamlit Cloud gratuito)"
        echo ""
        read -p "Digite a URL do seu repositório GitHub: " github_url
        
        if [ ! -z "$github_url" ]; then
            git remote add origin $github_url
            git branch -M main
            git push -u origin main
            echo "✅ Código enviado para GitHub!"
            echo ""
            echo "Próximos passos:"
            echo "1. Acesse: https://share.streamlit.io"
            echo "2. Clique 'Sign in with GitHub'"
            echo "3. Clique 'New app'"
            echo "4. Repository: $(basename $github_url .git)"
            echo "5. Branch: main"
            echo "6. Main file path: app.py"
            echo "7. Clique 'Deploy!'"
        fi
        ;;
    2)
        echo "🔧 Preparando para Heroku..."
        if ! command -v heroku &> /dev/null; then
            echo "❌ Heroku CLI não encontrado."
            echo "Instale em: https://devcenter.heroku.com/articles/heroku-cli"
            exit 1
        fi
        
        echo "📦 Criando app no Heroku..."
        heroku create dashboard-franqueadoras-analytics
        git push heroku main
        echo "✅ Deploy no Heroku concluído!"
        ;;
    3)
        echo "🚄 Preparando para Railway..."
        echo "1. Acesse: https://railway.app"
        echo "2. Conecte sua conta GitHub"
        echo "3. Selecione este repositório"
        echo "4. Railway detectará automaticamente que é Streamlit"
        echo "5. Deploy automático!"
        ;;
    4)
        echo "🎨 Preparando para Render..."
        echo "1. Acesse: https://render.com"
        echo "2. Conecte sua conta GitHub"
        echo "3. Selecione este repositório"
        echo "4. Configure:"
        echo "   - Build Command: pip install -r requirements.txt"
        echo "   - Start Command: streamlit run app.py --server.port=\$PORT --server.address=0.0.0.0"
        ;;
    5)
        echo "🖥️ Preparando para servidor interno..."
        echo ""
        echo "Arquivos criados para servidor interno:"
        echo "✅ Dockerfile - Para containerização"
        echo "✅ docker-compose.yml - Para orquestração"
        echo "✅ nginx.conf - Para proxy reverso"
        echo ""
        echo "Para executar:"
        echo "1. Copie todos os arquivos para o servidor"
        echo "2. Execute: docker-compose up -d"
        echo "3. Acesse: http://SEU_SERVIDOR:8501"
        ;;
    *)
        echo "❌ Opção inválida"
        exit 1
        ;;
esac

echo ""
echo "🎉 Deploy preparado com sucesso!"
echo ""
echo "📋 Lembre-se:"
echo "- Configure acesso aos dados Excel"
echo "- Teste o dashboard antes de compartilhar"
echo "- Configure permissões de acesso conforme necessário"
