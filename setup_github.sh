#!/bin/bash

# Script para configurar e subir o projeto ao GitHub
# Uso: ./setup_github.sh <seu-usuario> <nome-repositorio>

set -e

echo "🚀 Configurando o projeto para o GitHub..."

# Verifica se os parâmetros foram fornecidos
if [ $# -ne 2 ]; then
    echo "Uso: $0 <seu-usuario> <nome-repositorio>"
    echo "Exemplo: $0 antoniovelez jogo-cobra-python"
    exit 1
fi

GITHUB_USER=$1
REPO_NAME=$2
REPO_URL="https://github.com/$GITHUB_USER/$REPO_NAME.git"

echo "📝 Informações do repositório:"
echo "   Usuário: $GITHUB_USER"
echo "   Nome: $REPO_NAME"
echo "   URL: $REPO_URL"
echo ""

# Verifica se já é um repositório Git
if [ -d ".git" ]; then
    echo "⚠️  Já é um repositório Git. Pulando inicialização."
else
    echo "📦 Inicializando repositório Git..."
    git init
fi

# Adiciona todos os arquivos
echo "📁 Adicionando arquivos ao Git..."
git add .

# Faz o commit
echo "✅ Fazendo commit inicial..."
git commit -m "🚀 Primeiro commit - Jogo da Cobra com Sistema de Níveis"

# Verifica se já tem remote configurado
if git remote get-url origin > /dev/null 2>&1; then
    echo "⚠️  Remote já configurado. Atualizando URL..."
    git remote set-url origin $REPO_URL
else
    echo "🔗 Configurando remote..."
    git remote add origin $REPO_URL
fi

# Faz o push
echo "📤 Enviando para o GitHub..."
git branch -M main
git push -u origin main

echo ""
echo "🎉 Projeto enviado com sucesso!"
echo "   Acesse: $REPO_URL"
echo "   Para fazer novos commits, use:"
echo "   git add ."
echo "   git commit -m 'mensagem'"
echo "   git push"