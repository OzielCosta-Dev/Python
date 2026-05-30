# ATM Simulator

Este repositório contém um pequeno simulador de caixa eletrônico (ATM) escrito em Python.

## Sobre
O programa solicita ao usuário um valor de saque em reais e calcula quantas notas de cada denominação são necessárias para compor o valor solicitado.

Notas usadas:
- R$ 50
- R$ 20
- R$ 10
- R$ 1

## Requisitos
- Python 3.x

## Como usar
1. Abra o terminal na pasta do projeto:
   ```bash
   cd "c:\Users\User\Desktop\Dev Club\Python\python-atm-simulator"
   ```
2. Execute o script:
   ```bash
   python atm_simulator.py
   ```
3. Informe o valor do saque quando solicitado.

## Exemplo
```text
==============================
    Bem-vindo ao ATM Simulator
==============================
Digite o valor a ser sacado: R$ 138
Total de 2 cedulas de R$ 50.
Total de 1 cedulas de R$ 20.
Total de 1 cedulas de R$ 10.
Total de 8 cedulas de R$ 1.
==============================
Saque Realizado com Sucesso!
```

## Observações
- O valor deve ser um número inteiro maior que zero.
- Se for informado um valor inválido, o programa exibirá uma mensagem de erro.
