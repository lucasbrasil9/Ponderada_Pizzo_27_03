# Complexidade Ciclomática — Calculadora Python

## Programação

```python
def calculadora():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    print("\nEscolha a operação:")
    print("1 - SOMA")
    print("2 - SUBTRAÇÃO")
    print("3 - MULTIPLICAÇÃO")
    print("4 - DIVISÃO")

    op = input("\nDigite o número da operação desejada: ")

    if op == "1":
        resultado = num1 + num2
        print(f"\nResultado: {num1} + {num2} = {resultado}")
    elif op == "2":
        resultado = num1 - num2
        print(f"\nResultado: {num1} - {num2} = {resultado}")
    elif op == "3":
        resultado = num1 * num2
        print(f"\nResultado: {num1} × {num2} = {resultado}")
    elif op == "4":
        if num2 == 0:
            print("\nErro: Divisão por zero não é permitida!")
        else:
            resultado = num1 / num2
            print(f"\nResultado: {num1} ÷ {num2} = {resultado}")
    else:
        print("\nOperação inválida!")

calculadora()
```

## Grafo de Fluxo de Controle (GFC)

### Nós

| Nó | Descrição |
|----|-----------|
| 1  | Início — entrada de `num1`, `num2` e `op` |
| 2  | Decisão: `op == "1"` ? (SOMA) |
| 3  | Processo: `resultado = num1 + num2` |
| 4  | Decisão: `op == "2"` ? (SUBTRAÇÃO) |
| 5  | Processo: `resultado = num1 - num2` |
| 6  | Decisão: `op == "3"` ? (MULTIPLICAÇÃO) |
| 7  | Processo: `resultado = num1 * num2` |
| 8  | Decisão: `op == "4"` ? (DIVISÃO) |
| 9  | Decisão: `num2 == 0` ? |
| 10 | Processo: Erro — divisão por zero |
| 11 | Processo: `resultado = num1 / num2` |
| 12 | Processo: Operação inválida |
| 13 | Fim — exibe resultado |

### Representação do Grafo

```mermaid
flowchart TD
    N1([1. Início\nEntrada: num1, num2, op])
    N2{2. op == '1'?\nSOMA}
    N3[3. resultado = num1 + num2]
    N4{4. op == '2'?\nSUBTRAÇÃO}
    N5[5. resultado = num1 - num2]
    N6{6. op == '3'?\nMULTIPLICAÇÃO}
    N7[7. resultado = num1 × num2]
    N8{8. op == '4'?\nDIVISÃO}
    N9{9. num2 == 0?}
    N10[10. Erro: Divisão por zero]
    N11[11. resultado = num1 / num2]
    N12[12. Operação inválida]
    N13([13. Fim\nExibe resultado])

    N1 --> N2
    N2 -- Sim --> N3
    N2 -- Não --> N4
    N3 --> N13
    N4 -- Sim --> N5
    N4 -- Não --> N6
    N5 --> N13
    N6 -- Sim --> N7
    N6 -- Não --> N8
    N7 --> N13
    N8 -- Sim --> N9
    N8 -- Não --> N12
    N9 -- Sim --> N10
    N9 -- Não --> N11
    N10 --> N13
    N11 --> N13
    N12 --> N13
```

### Arestas

| Aresta | Origem → Destino | Condição |
|--------|-----------------|----------|
| 1  | 1 → 2  | — |
| 2  | 2 → 3  | `op == "1"` (Verdadeiro) |
| 3  | 2 → 4  | `op != "1"` (Falso) |
| 4  | 3 → 13 | — |
| 5  | 4 → 5  | `op == "2"` (Verdadeiro) |
| 6  | 4 → 6  | `op != "2"` (Falso) |
| 7  | 5 → 13 | — |
| 8  | 6 → 7  | `op == "3"` (Verdadeiro) |
| 9  | 6 → 8  | `op != "3"` (Falso) |
| 10 | 7 → 13 | — |
| 11 | 8 → 9  | `op == "4"` (Verdadeiro) |
| 12 | 8 → 12 | `op != "4"` (Falso) |
| 13 | 9 → 10 | `num2 == 0` (Verdadeiro) |
| 14 | 9 → 11 | `num2 != 0` (Falso) |
| 15 | 10 → 13 | — |
| 16 | 11 → 13 | — |
| 17 | 12 → 13 | — |

**Total: E = 17 arestas, N = 13 nós**

## Cálculo da Complexidade Ciclomática

### Fórmula de McCabe: V(G) = E − N + 2P

| Símbolo | Significado | Valor |
|---------|-------------|-------|
| **E** | Número de arestas | 17 |
| **N** | Número de nós | 13 |
| **P** | Componentes conexos | 1 |

```
V(G) = E − N + 2P
V(G) = 17 − 13 + 2 × 1
V(G) = 6
```

### Verificação: V(G) = Número de predicados + 1

| # | Predicado (ponto de decisão) |
|---|------------------------------|
| 1 | `op == "1"` |
| 2 | `op == "2"` |
| 3 | `op == "3"` |
| 4 | `op == "4"` |
| 5 | `num2 == 0` |

```
V(G) = 5 + 1 = 6  ✓
```

### Caminhos Independentes (Basis Paths)

| Caminho | Trajeto | Descrição |
|---------|---------|-----------|
| P1 | 1 → 2 → 3 → 13 | SOMA |
| P2 | 1 → 2 → 4 → 5 → 13 | SUBTRAÇÃO |
| P3 | 1 → 2 → 4 → 6 → 7 → 13 | MULTIPLICAÇÃO |
| P4 | 1 → 2 → 4 → 6 → 8 → 9 → 11 → 13 | DIVISÃO normal |
| P5 | 1 → 2 → 4 → 6 → 8 → 9 → 10 → 13 | DIVISÃO por zero |
| P6 | 1 → 2 → 4 → 6 → 8 → 12 → 13 | Operação inválida |

### Interpretação

> **V(G) = 6** significa que o programa possui **6 caminhos de teste independentes**.
> Valor dentro da faixa ideal (≤ 10), indicando código de **baixa complexidade** e fácil manutenção.
