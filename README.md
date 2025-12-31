# Projeto01 Calculadorapython EBAC
Calculadora com instalador do python 3 caso necessário

Este projeto consiste em uma calculadora desenvolvida em Python e um script de automação em Bash para execução no ambiente Linux.

## Explicação do código Python
O arquivo 'calculadoraEbac.py' utiliza:
* **Entrada de dados:** 'input()' para receber números e a operação desejada.
* **Tratamento de dados:** Conversão de strings para 'float' e 'int'.
* **Estrutura Condicional:** Blocos 'if', 'ellif' e 'else' para selecionar a operação matemática
* **Segurança:** Verificação para impedir a divisão por zero.

## Como executar o arquivo (Atvd2.sh) .sh:
Executar a calculadora no Linux, no meu caso o Ubuntu, é bem simples, basta:

1. **Dê permissão de execução ao arquivo:**
**Abra o seu ambiente Linux no usuário admnistrador e em seguida localize o programa, no meu caso:**

bash
/home/fl1p/modulo1/linux/python
ls
'Atvd2.sh' 'calculadoraEbac.py'

**Para adicionar permissão de execução:**
Para adicionar a permissão basta adicionar as permissões -xrw (7) para o usuário admin e a permissão -r (4) para os demais, ficando:

chmod 744 calculadora.sh

## Verificação de instalação do Python 3
O script conta com um verificador de instalação do Python 3 onde, caso necessário, ele instale o python no sistema para rodar o programa sem erros.