# String Character Count

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Status](https://img.shields.io/badge/status-ativo-success)

## Visão Geral

Utilitário de linha de comando em um único arquivo (`app.py`) que analisa uma palavra ou frase digitada pelo usuário e **conta a frequência de cada letra do alfabeto** (A–Z, considerando maiúsculas e minúsculas como a mesma letra). O resultado é exibido em três formatos: a tupla contada, a lista ordenada por frequência (decrescente) e a resposta final sem as letras ausentes.

## Tecnologias Utilizadas

| Categoria       | Tecnologia | Uso no projeto                    |
|-----------------|------------|-----------------------------------|
| Linguagem       | Python 3   | Script único com lógica do contador |
| Sintaxe         | `match`/`case` | Contagem de letras por padrão de correspondência |

## Arquitetura & Funcionalidades

### Funcionalidades implementadas

- **Entrada interativa** — solicita uma palavra/frase ao usuário via `input()`.
- **Contagem de letras** — percorre cada caractere e acumula a frequência de A a Z (case-insensitive) usando `match`/`case`.
- **Ordenação por frequência** — algoritmo próprio (bubble sort) que ordena as letras da mais para a menos frequente.
- **Filtro de ausentes** — remove da resposta final as letras com contagem zero.
- **Três formatos de saída** — tupla contada, lista ordenada e resposta final.

### Fluxo do programa

```mermaid
flowchart LR
    A[input - palavra/frase] --> B[count_character<br/>match case A-Z]
    B --> C[Tupla Contada]
    C --> D[sort - bubble sort desc]
    D --> E[Lista Ordenada]
    E --> F[remove_zero]
    F --> G[Resposta final]
```

## Instalação e Configuração

### Pré-requisitos

- Python 3.10 ou superior (necessário para a sintaxe `match`/`case`)

### Passos

```bash
# Clone o repositório
git clone https://github.com/Macorfilho/string-character-count.git
cd string-character-count
```

Nenhuma dependência externa é necessária.

## Como Executar / Exemplos de Uso

```bash
python app.py
```

O programa exibe a mensagem `Digite uma Palavra/Frase` e aguarda a entrada. Exemplo:

```text
Digite uma Palavra/Frase
alura

Tupla Contada:
(('A', 2), ('B', 0), ...)

Lista Ordenada:
[('A', 2), ('L', 1), ('R', 1), ('U', 1), ...]

Resposta:
[('A', 2), ('L', 1), ('R', 1), ('U', 1)]
```

## Contato / Créditos

Desenvolvido por Marcelo R. Corner Filho.

- Portfólio: https://marcelocorner.dev
- GitHub: https://github.com/Macorfilho
- LinkedIn: https://www.linkedin.com/in/marcelocorner