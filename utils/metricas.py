import pandas as pd


def aplicar_filtros(df: pd.DataFrame, ui) -> pd.DataFrame:
    """Cria filtros na sidebar e devolve dataframe filtrado."""
    data_min, data_max = df["data"].min().date(), df["data"].max().date()

    periodo = ui.date_input(
        "Período",
        value=(data_min, data_max),
        min_value=data_min,
        max_value=data_max,
    )

    produtos = sorted(df["produto"].dropna().unique())
    categorias = sorted(df["categoria"].dropna().unique())

    produtos_sel = ui.multiselect("Produtos", produtos, default=produtos)
    categorias_sel = ui.multiselect("Categorias", categorias, default=categorias)

    df_filtrado = df.copy()

    if periodo and len(periodo) == 2:
        inicio, fim = periodo
        df_filtrado = df_filtrado.loc[
            (df_filtrado["data"] >= pd.to_datetime(inicio))
            & (df_filtrado["data"] <= pd.to_datetime(fim))
        ]

    if produtos_sel:
        df_filtrado = df_filtrado[df_filtrado["produto"].isin(produtos_sel)]

    if categorias_sel:
        df_filtrado = df_filtrado[df_filtrado["categoria"].isin(categorias_sel)]

    return df_filtrado


def calcular_metricas(df: pd.DataFrame) -> dict:
    entradas_df = df[df["tipo"] == "entrada"].copy()
    saidas_df = df[df["tipo"] == "saida"].copy()

    entradas = entradas_df["valor"].sum()
    saidas = saidas_df["valor"].sum()
    saldo = entradas - saidas

    vendas_por_produto = (
        entradas_df.groupby("produto")
        .agg(
            quantidade_total=("quantidade", "sum"),
            faturamento=("valor", "sum"),
        )
        .reset_index()
        .sort_values("quantidade_total", ascending=False)
    )

    faturamento_categoria = (
        entradas_df.groupby("categoria")["valor"]
        .sum()
        .reset_index()
        .rename(columns={"valor": "faturamento"})
        .sort_values("faturamento", ascending=False)
    )

    total_quantidade_vendida = entradas_df["quantidade"].sum()
    ticket_medio = entradas / total_quantidade_vendida if total_quantidade_vendida else 0

    margem = (saldo / entradas * 100) if entradas else 0

    produto_mais_vendido = (
        vendas_por_produto.iloc[0]["produto"] if not vendas_por_produto.empty else "-"
    )

    produto_menos_vendido = (
        vendas_por_produto.iloc[-1]["produto"] if not vendas_por_produto.empty else "-"
    )

    produto_mais_lucrativo = (
        vendas_por_produto.sort_values("faturamento", ascending=False).iloc[0]["produto"]
        if not vendas_por_produto.empty
        else "-"
    )

    resumo_produto = vendas_por_produto.rename(
        columns={
            "quantidade_total": "Quantidade",
            "faturamento": "Faturamento",
        }
    )

    resumo_categoria = faturamento_categoria.rename(
        columns={"faturamento": "Faturamento"}
    )

    entradas_tempo = (
        entradas_df.groupby("data")["valor"]
        .sum()
        .reset_index()
        .rename(columns={"valor": "entradas"})
    )

    saidas_tempo = (
        saidas_df.groupby("data")["valor"]
        .sum()
        .reset_index()
        .rename(columns={"valor": "saidas"})
    )

    df_tempo = pd.merge(entradas_tempo, saidas_tempo, on="data", how="outer").fillna(0)
    df_tempo = df_tempo.sort_values("data")
    df_tempo["saldo_dia"] = df_tempo["entradas"] - df_tempo["saidas"]
    df_tempo["saldo_acumulado"] = df_tempo["saldo_dia"].cumsum()

    return {
        "total_entradas": entradas,
        "total_saidas": saidas,
        "saldo_total": saldo,
        "ticket_medio": ticket_medio,
        "margem": margem,
        "produto_mais_vendido": produto_mais_vendido,
        "produto_menos_vendido": produto_menos_vendido,
        "produto_mais_lucrativo": produto_mais_lucrativo,
        "resumo_produto": resumo_produto,
        "resumo_categoria": resumo_categoria,
        "vendas_por_produto": vendas_por_produto,
        "faturamento_categoria": faturamento_categoria,
        "serie_temporal": df_tempo,
    }