# Dashboard Financeiro e de Vendas

Aplicação em Streamlit para analisar planilhas Excel de fluxo de caixa e vendas. Envie um arquivo `.xlsx` com o modelo especificado e visualize métricas, cards e gráficos interativos.

## Requisitos

- Python 3.10+
- Dependências: veja `requirements.txt`

## Instalação

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Execução

```bash
streamlit run app.py
```

## Modelo de planilha esperado

Colunas obrigatórias (case-insensitive):

- data
- produto
- tipo (entrada|saida)
- valor
- quantidade
- categoria

## Fluxo de uso

1. Abra o app Streamlit.
2. Faça o upload da planilha `.xlsx`.
3. Ajuste filtros de período, produto ou categoria.
4. Consulte cards, gráficos e tabelas gerados.

## Estrutura

- `app.py` — interface Streamlit, filtros, exibição de métricas e gráficos.
- `utils/leitura.py` — leitura e padronização da planilha.
- `utils/validacao.py` — validação de colunas e tipos.
- `utils/metricas.py` — cálculo de indicadores e filtros.
- `utils/graficos.py` — gráficos Plotly.

## Próximos passos sugeridos

- Comparar múltiplos meses.
- Exportar PDF do dashboard.
- Suporte a múltiplos arquivos e mapeamento de colunas.
