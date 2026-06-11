# 💰 Simulador de Investimento

## Descrição

Este projeto foi desenvolvido em Python para praticar conceitos básicos de programação.

O programa solicita ao usuário um valor de depósito inicial e uma taxa de juros. Em seguida, calcula a evolução do saldo durante 24 meses, exibindo o valor acumulado a cada mês e o ganho total obtido ao final do período.

## Funcionalidades

* Recebe um depósito inicial.
* Recebe uma taxa de juros informada pelo usuário.
* Calcula o saldo mês a mês.
* Exibe o saldo atualizado durante 24 meses.
* Mostra o ganho total ao final da simulação.

## Tecnologias Utilizadas

* Python 3

## Código

```python
deposito = float(input("Insira o valor do deposito: "))
taxa = float(input("Insira o valor do taxa de juros: "))
mes = 1
saldo = deposito

while mes <= 24:
    saldo = saldo + ((saldo * taxa) / 100)
    print(f"mes {mes}: o Saldo é de ={saldo:5.2f} R$")
    mes += 1

print(f"Total de ganho com juros nesse periodo foi de {saldo-deposito:5.2f} R$")
```

## Exemplo de Uso

```text
Insira o valor do deposito: 1000
Insira o valor do taxa de juros: 10

mes 1: o Saldo é de =1100.00 R$
mes 2: o Saldo é de =1210.00 R$
mes 3: o Saldo é de =1331.00 R$
...
```

## Conceitos Praticados

* Variáveis
* Entrada de dados com `input()`
* Conversão de tipos com `float()`
* Estrutura de repetição `while`
* Operadores matemáticos
* Acumuladores
* Formatação de saída

## Estrutura do Projeto

```text
simulador-investimento/
│
├── investimento.py
└── README.md
```

## Melhorias Futuras

* Permitir que o usuário escolha a quantidade de meses.
* Validar valores inválidos.
* Exibir os resultados em formato de tabela.
* Criar uma interface gráfica com Tkinter.










