# Sistema de Atendimento e Analise

Projeto simples em Python para gerenciar atendimentos de uma clinica ou central de atendimento.

## Criadores

- Rai Charles Ramos
- Ellen Leticia Correia
- Gabriela Dias
- Giovanna Borba
- João Arthur
- Matheus Reis
- Nathan Victor
- Samuel Lopes

### UNASP - CENTRO ADVENTISTA DE SÃO PAULO

## Objetivo

Cadastrar clientes e atendentes, controlar filas de atendimento, registrar historico, gerar relatorios e salvar os dados em arquivos locais.

## Funcionalidades

- Cadastro de clientes.
- Cadastro de atendentes.
- Fila comum.
- Fila de prioridade.
- Chamada do proximo atendimento.
- Finalizacao de atendimento.
- Historico por cliente.
- Desfazer ultima finalizacao.
- Remocao de clientes inativos.
- Busca por cliente usando busca binaria.
- Relatorio de tempo medio.
- Top 5 clientes mais atendidos.
- Filtro por data.
- Exportacao para CSV.
- Alertas de tempo alto de espera.

## Estruturas de dados usadas

- Vetor nao ordenado para armazenamento simples dos cadastros.
- Vetor ordenado para busca binaria de clientes por ID.
- Fila comum para clientes sem prioridade.
- Fila de prioridade para clientes prioritarios.
- Pilha para desfazer a ultima finalizacao.
- Lista encadeada para controlar clientes ativos.
- Insertion sort para ordenar dados em buscas e relatorios.
- Busca binaria recursiva para localizar cliente por ID.

## Como executar

Entre na pasta do projeto:

```bash
cd sistema_atendimento
```

Execute:

```bash
python principal.py
```

## Como rodar os testes

Na pasta anterior ao projeto, execute:

```bash
python -m unittest discover sistema_atendimento/testes -p "teste_*.py"
```

## Persistencia

Os dados ficam na pasta `dados`.

- `clientes.json`: clientes cadastrados.
- `atendentes.json`: atendentes cadastrados.
- `atendimentos.json`: atendimentos aguardando, em andamento e finalizados.
- `relatorios.csv`: arquivo gerado na exportacao.
- `logs.txt`: registro simples de operacoes importantes.

## Exemplos de uso

1. Cadastre um cliente.
2. Cadastre um atendente.
3. Abra um atendimento para o cliente.
4. Chame o proximo atendimento.
5. Finalize informando a duracao em minutos.
6. Consulte relatorios ou historico.

## Observacoes

O projeto usa somente Python puro e arquivos locais. O foco e clareza, organizacao e funcionamento basico para atividade de faculdade.
