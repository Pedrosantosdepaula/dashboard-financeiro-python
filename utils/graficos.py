import plotly.express as px
import pandas as pd


TEMPLATE = "plotly_white"

CORES = {
    "entrada": "#16a34a",
    "saida": "#dc2626",
    "primaria": "#2563eb",
    "secundaria": "#64748b",
}


def estilo_padrao(fig):
    fig.update_layout(
        template=TEMPLATE,
        title_font_size=20,
        title_font_color="#0f172a",
        font=dict(family="Inter", size=13),
        margin=dict(l=20, r=20, t=50, b=20),
        plot_bgcolor="white",
        paper_bgcolor="white",
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#e2e8f0",
    )

    fig.update_yaxes(
        gridcolor="#e2e8f0",
    )

    return fig


def grafico_receitas_vs_despesas(metricas):

    df = pd.DataFrame(
        {
            "Tipo": ["Entradas", "Saídas"],
            "Valor": [metricas["total_entradas"], metricas["total_saidas"]],
        }
    )

    fig = px.bar(
        df,
        x="Tipo",
        y="Valor",
        color="Tipo",
        color_discrete_map={
            "Entradas": CORES["entrada"],
            "Saídas": CORES["saida"],
        },
        text_auto=".2s",
        title="Receitas x Despesas",
    )

    fig.update_traces(
        marker_line_width=0,
    )

    fig.update_layout(showlegend=False)

    return estilo_padrao(fig)


def grafico_vendas_por_produto(metricas):

    df = metricas["vendas_por_produto"]

    if df.empty:
        return px.bar(title="Vendas por Produto (sem dados)")

    df = df.sort_values("quantidade_total", ascending=True)

    fig = px.bar(
        df,
        x="quantidade_total",
        y="produto",
        orientation="h",
        title="Produtos Mais Vendidos",
        labels={
            "produto": "Produto",
            "quantidade_total": "Quantidade Vendida",
        },
        text_auto=True,
        color_discrete_sequence=[CORES["primaria"]],
    )

    fig.update_traces(marker_line_width=0)

    return estilo_padrao(fig)


def grafico_faturamento_por_categoria(metricas):

    df = metricas["faturamento_categoria"]

    if df.empty:
        return px.pie(title="Faturamento por Categoria (sem dados)")

    fig = px.pie(
        df,
        names="categoria",
        values="faturamento",
        title="Distribuição de Faturamento por Categoria",
        hole=0.45,
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
    )

    return estilo_padrao(fig)


def grafico_evolucao_financeira(df_tempo):

    if df_tempo.empty:
        return px.line(title="Evolução Financeira (sem dados)")

    fig = px.line(
        df_tempo,
        x="data",
        y="saldo_acumulado",
        title="Evolução do Saldo ao Longo do Tempo",
        markers=True,
        color_discrete_sequence=[CORES["primaria"]],
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=7),
    )

    return estilo_padrao(fig)