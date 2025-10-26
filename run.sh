#!/bin/bash

# Verifica se o diretório 'venv' existe
if [ ! -d "venv" ]; then
    echo "Ambiente virtual não encontrado. Criando..."
    python3 -m venv venv
    echo "Ambiente virtual criado."

    # Verifica se o arquivo 'requirements.txt' existe
    if [ -f "requirements.txt" ]; then
        echo "Instalando dependências..."
        source venv/bin/activate
        pip install -r requirements.txt
        echo "Dependências instaladas."
    else
        echo "Arquivo 'requirements.txt' não encontrado. Nenhuma dependência instalada."
    fi
fi

# Ativa o ambiente virtual
source venv/bin/activate

# Verifica se o Python está instalado no ambiente virtual
if ! command -v python3 &> /dev/null; then
    echo "Erro: Python não encontrado no ambiente virtual!"
    deactivate
    exit 1
fi

# Executa o jogo
python3 main.py
