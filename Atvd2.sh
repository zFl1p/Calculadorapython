#!/bin/bash

echo 'Iniciando Calculadora...'

#Verificação dos requisitos do programa
if ! command -v python3 &> /dev/null; then
    echo 'Python 3 não encontrado. Iniciando instalação...'
    sudo apt update
    sudo apt install python3 -y
else
    echo 'Python 3 já instalado. Iniciando calculadora...'
fi

#Execução do Programa
if [ -f 'calculadoraEbac.py' ]; then
    echo 'Executando Calculadora...'
    python3 ./calculadoraEbac.py
else
    echo 'Erro: O arquivo calculadoraEbac.py não foi encontrado.'
fi

echo 'Calculadora encerrada.'
