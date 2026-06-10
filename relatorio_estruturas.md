# Relatorio de Estruturas e Big-O

## Vetor nao ordenado

- Uso: armazenamento simples de clientes, atendentes e atendimentos carregados dos arquivos JSON.
- Insercao: O(1)
- Busca simples: O(n)

## Vetor ordenado

- Uso: lista de clientes ordenada por ID antes da busca binaria.
- Insercao com ordenacao: O(n²) usando insertion sort.
- Busca: O(log n) usando busca binaria.

## Fila comum

- Insercao: O(1)
- Remocao: O(1)
- Uso: atendimento de clientes sem prioridade por ordem de chegada.

## Fila de prioridade

- Insercao: O(1)
- Remocao: O(1)
- Uso: atendimento de clientes prioritarios antes da fila comum, mantendo ordem de chegada.

## Pilha

- Insercao: O(1)
- Remocao: O(1)
- Uso: desfazer a ultima finalizacao de atendimento.

## Lista encadeada

- Insercao: O(n), pois o projeto insere no final para manter a ordem.
- Remocao: O(n)
- Busca: O(n)
- Uso: controle de clientes ativos e remocao de clientes inativos.

## Busca binaria

- Busca: O(log n)
- Uso: localizar cliente por ID em um vetor ordenado.
- Neste projeto, a busca binaria foi implementada de forma recursiva.

## Ordenacao

- Algoritmo escolhido: insertion sort.
- Melhor caso: O(n)
- Caso medio: O(n²)
- Pior caso: O(n²)
- Uso: ordenar clientes por ID, ordenar top 5 clientes e ordenar atendimentos por data.

## Recursao

- Uso: busca binaria recursiva.
- Motivo: a cada chamada, metade do vetor e descartada.
- Complexidade: O(log n)
