import streamlit as st
import pandas as pd

from utils.leitura import carregar_planilha
from utils.validacao import validar_planilha
from utils.metricas import calcular_metricas, aplicar_filtros
from utils.graficos import (
    grafico_receitas_vs_despesas,
    grafico_vendas_por_produto,
    grafico_faturamento_por_categoria,
    grafico_evolucao_financeira,
)

st.set_page_config(
    page_title="Dashboard de Análise Financeira",
    page_icon="📊",
    layout="wide",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #f8fafc 0%, #eef2ff 100%);
}

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 2rem;
    max-width: 1400px;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #0f172a;
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] * {
    color: #f8fafc !important;
}

.sidebar-card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 16px;
}

/* UPLOAD */
section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.05);
    border: 1px dashed rgba(255,255,255,0.22);
    border-radius: 14px;
    padding: 10px;
}

section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
    background: rgba(255,255,255,0.06) !important;
    border: 1px dashed rgba(255,255,255,0.28) !important;
    border-radius: 14px !important;
    padding: 14px !important;
}

section[data-testid="stSidebar"] button[kind="secondary"] {
    background: #2563eb !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

section[data-testid="stSidebar"] button[kind="secondary"]:hover {
    background: #1d4ed8 !important;
    color: white !important;
}

section[data-testid="stSidebar"] small {
    color: #cbd5e1 !important;
}

/* HERO */
.hero {
    background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 55%, #38bdf8 100%);
    padding: 28px 30px;
    border-radius: 22px;
    color: white;
    box-shadow: 0 18px 45px rgba(15, 23, 42, 0.18);
    margin-bottom: 22px;
}

.hero-badge {
    display: inline-block;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.18);
    color: #e0f2fe;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 0.84rem;
    font-weight: 600;
    margin-bottom: 14px;
}

.hero h1 {
    color: white !important;
    font-size: 2rem !important;
    margin: 0 0 8px 0 !important;
    font-weight: 700 !important;
}

.hero p {
    margin: 0;
    font-size: 1rem;
    color: rgba(255,255,255,0.90);
    max-width: 900px;
    line-height: 1.6;
}

/* COLUNAS */
div[data-testid="column"] {
    padding-left: 8px;
    padding-right: 8px;
}

/* CARDS */
.kpi-card {
    background: rgba(255,255,255,0.90);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(226,232,240,0.95);
    border-radius: 20px;
    padding: 24px 20px 20px 20px;
    box-shadow: 0 10px 30px rgba(15, 23, 42, 0.07);
    min-height: 170px;
    margin-top: 4px;
}

.kpi-label {
    font-size: 0.92rem;
    color: #64748b;
    margin-bottom: 10px;
    font-weight: 600;
}

.kpi-value {
    font-size: 1.8rem;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.2;
    margin-bottom: 10px;
}

.kpi-footer {
    font-size: 0.86rem;
    color: #94a3b8;
    line-height: 1.5;
}

/* SEÇÕES */
.section-card {
    background: rgba(255,255,255,0.84);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.7);
    border-radius: 22px;
    padding: 26px;
    margin-top: 28px;
    box-shadow: 0 12px 34px rgba(15, 23, 42, 0.06);
}

.section-header-card {
    margin-bottom: 18px;
}

.section-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    margin-bottom: 20px;
}

.section-title h2 {
    margin: 0 !important;
    font-size: 1.28rem !important;
    color: #0f172a !important;
}

.section-title p {
    margin: 6px 0 0 0;
    color: #64748b;
    font-size: 0.95rem;
}

.section-chip {
    background: #dbeafe;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
    padding: 8px 12px;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 700;
    white-space: nowrap;
}

.info-banner {
    background: linear-gradient(135deg, #eff6ff 0%, #f8fafc 100%);
    border: 1px solid #dbeafe;
    border-radius: 16px;
    padding: 14px 16px;
    color: #1e3a8a;
    font-size: 0.95rem;
    margin-bottom: 18px;
}

.table-title {
    font-size: 1rem;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 10px;
    margin-top: 14px;
}

.small-muted {
    color: #64748b;
    font-size: 0.9rem;
    margin-bottom: 10px;
}

/* TABELAS */
div[data-testid="stDataFrame"] {
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    overflow: hidden;
    margin-top: 10px;
    margin-bottom: 18px;
}

/* GRÁFICOS */
div[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 12px 12px 6px 12px;
    margin-bottom: 12px;
}

hr.custom-divider {
    border: none;
    border-top: 1px solid #dbe2ea;
    margin: 20px 0 10px 0;
}

/* TABS */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    margin-bottom: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #eef2ff;
    border-radius: 999px;
    padding: 8px 16px;
}

.stTabs [aria-selected="true"] {
    background: #1d4ed8 !important;
    color: white !important;
}

/* ALERTAS */
.stAlert {
    border-radius: 16px;
}

/* METRIC PADRÃO */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e2e8f0;
    padding: 14px;
    border-radius: 16px;
    margin-bottom: 12px;
}

/* INPUTS SIDEBAR */
section[data-testid="stSidebar"] .stSelectbox,
section[data-testid="stSidebar"] .stDateInput,
section[data-testid="stSidebar"] .stMultiSelect {
    margin-bottom: 14px;
}

@media (max-width: 900px) {
    .hero {
        padding: 22px 18px;
    }

    .hero h1 {
        font-size: 1.6rem !important;
    }

    .kpi-value {
        font-size: 1.45rem;
    }

    .section-card {
        padding: 18px;
    }
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def formatar_moeda(valor):
    try:
        return f"R$ {float(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except Exception:
        return "R$ 0,00"


def formatar_percentual(valor):
    try:
        return f"{float(valor):.2f}%".replace(".", ",")
    except Exception:
        return "0,00%"


def render_hero():
    st.markdown(
        """
        <div class="hero">
            <div class="hero-badge">Dashboard profissional de análise mensal</div>
            <h1>Dashboard de Análise Financeira</h1>
            <p>
                Envie sua planilha Excel e visualize rapidamente entradas, saídas, saldo do período,
                produtos com melhor desempenho e gráficos que ajudam na tomada de decisão.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def mostrar_cards(metricas):
    st.markdown(
        """
        <div class="section-card section-header-card">
            <div class="section-header">
                <div class="section-title">
                    <h2>Visão Geral do Período</h2>
                    <p>Os principais indicadores para análise rápida do negócio.</p>
                </div>
                <div class="section-chip">Indicadores principais</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4, gap="large")

    cards = [
        (
            col1,
            "💰 Total de Entradas",
            formatar_moeda(metricas.get("total_entradas", 0)),
            "Somatório de todas as receitas do período.",
        ),
        (
            col2,
            "📉 Total de Saídas",
            formatar_moeda(metricas.get("total_saidas", 0)),
            "Somatório de todas as despesas do período.",
        ),
        (
            col3,
            "📊 Saldo do Período",
            formatar_moeda(metricas.get("saldo_total", 0)),
            "Diferença entre entradas e saídas.",
        ),
        (
            col4,
            "🏆 Produto Mais Vendido",
            str(metricas.get("produto_mais_vendido", "-")),
            "Produto com maior volume registrado.",
        ),
    ]

    for col, titulo, valor, rodape in cards:
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{titulo}</div>
                    <div class="kpi-value">{valor}</div>
                    <div class="kpi-footer">{rodape}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def mostrar_secao_financeira(metricas):
    st.markdown(
        """
        <div class="section-card">
            <div class="section-header">
                <div class="section-title">
                    <h2>Resumo Financeiro</h2>
                    <p>Acompanhe receitas, despesas, margem e a evolução dos resultados ao longo do tempo.</p>
                </div>
                <div class="section-chip">Financeiro</div>
            </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="info-banner">
            Esta seção ajuda a entender rapidamente o comportamento financeiro do período selecionado.
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_metric_1, col_metric_2 = st.columns(2, gap="large")
    with col_metric_1:
        st.metric(
            "💳 Ticket médio",
            formatar_moeda(metricas.get("ticket_medio", 0)),
        )
        st.caption("Valor médio gerado por venda no período.")

    with col_metric_2:
        st.metric(
            "📈 Margem do período",
            formatar_percentual(metricas.get("margem", 0)),
        )
        st.caption("Percentual de lucro sobre as entradas.")

    st.markdown(
        """
        <div class="info-banner">
            📌 O que é Ticket Médio?
           É o valor médio gerado por venda. Quanto maior, mais cada venda contribui para o faturamento.<br><br>

            📌 O que é Margem?
            Representa quanto do dinheiro que entrou realmente virou resultado após descontar os gastos.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.plotly_chart(
            grafico_receitas_vs_despesas(metricas),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    with col2:
        st.plotly_chart(
            grafico_evolucao_financeira(metricas["serie_temporal"]),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    st.markdown("</div>", unsafe_allow_html=True)


def mostrar_secao_produtos(metricas):
    st.markdown(
        """
        <div class="section-card">
            <div class="section-header">
                <div class="section-title">
                    <h2>Análise de Produtos</h2>
                    <p>Veja os produtos com maior relevância e a distribuição do faturamento por categoria.</p>
                </div>
                <div class="section-chip">Produtos</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_top_1, col_top_2, col_top_3 = st.columns(3, gap="large")
    with col_top_1:
        st.metric(
            "🏆 Produto mais vendido",
            str(metricas.get("produto_mais_vendido", "-")),
        )
    with col_top_2:
        st.metric(
            "📦 Produto menos vendido",
            str(metricas.get("produto_menos_vendido", "-")),
        )
    with col_top_3:
        st.metric(
            "💰 Produto mais lucrativo",
            str(metricas.get("produto_mais_lucrativo", "-")),
        )

    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.plotly_chart(
            grafico_vendas_por_produto(metricas),
            use_container_width=True,
            config={"displayModeBar": False},
        )
    with col2:
        st.plotly_chart(
            grafico_faturamento_por_categoria(metricas),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    st.markdown('<div class="table-title">Resumo por Produto</div>', unsafe_allow_html=True)
    st.dataframe(metricas["resumo_produto"], use_container_width=True, height=260)

    st.markdown('<div class="table-title">Resumo por Categoria</div>', unsafe_allow_html=True)
    st.dataframe(metricas["resumo_categoria"], use_container_width=True, height=220)

    st.markdown("</div>", unsafe_allow_html=True)


def mostrar_secao_tabelas(metricas):
    st.markdown(
        """
        <div class="section-card">
            <div class="section-header">
                <div class="section-title">
                    <h2>Tabelas de Apoio</h2>
                    <p>Consulte os dados processados e confira a prévia da planilha carregada.</p>
                </div>
                <div class="section-chip">Dados</div>
            </div>
        """,
        unsafe_allow_html=True,
    )

    tab1, tab2 = st.tabs(["Dados filtrados", "Prévia da planilha"])

    with tab1:
        st.markdown(
            '<div class="small-muted">Tabela com os dados após aplicação dos filtros selecionados.</div>',
            unsafe_allow_html=True,
        )
        st.dataframe(metricas["dados_filtrados"], use_container_width=True, height=360)

    with tab2:
        st.markdown(
            '<div class="small-muted">Pré-visualização das primeiras linhas da planilha original.</div>',
            unsafe_allow_html=True,
        )
        st.dataframe(metricas["preview_planilha"], use_container_width=True, height=360)

    st.markdown("</div>", unsafe_allow_html=True)


def render_sidebar():
    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h3 style="margin-top:0; margin-bottom:8px;">Controle Financeiro</h3>
            <div style="font-size:0.95rem; line-height:1.5;">
                Faça o upload da planilha e analise os indicadores principais do seu negócio.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown("## Upload da Planilha")
    uploaded_file = st.sidebar.file_uploader(
        "Selecione um arquivo Excel (.xlsx)",
        type=["xlsx"],
        accept_multiple_files=False,
    )

    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h4 style="margin-top:0; margin-bottom:8px;">Como usar</h4>
            <div style="font-size:0.92rem; line-height:1.7;">
                1. Envie a planilha Excel<br>
                2. Ajuste os filtros disponíveis<br>
                3. Analise os indicadores e gráficos<br>
                4. Consulte as tabelas de apoio
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown(
        """
        <div class="sidebar-card">
            <h4 style="margin-top:0; margin-bottom:8px;">Formato esperado</h4>
            <div style="font-size:0.92rem; line-height:1.7;">
                Colunas obrigatórias:<br>
                <b>data</b>, <b>produto</b>, <b>tipo</b>, <b>valor</b>, <b>quantidade</b>, <b>categoria</b>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown("## Filtros")
    filtros_placeholder = st.sidebar.empty()

    return uploaded_file, filtros_placeholder


def main():
    render_hero()
    uploaded_file, filtros_placeholder = render_sidebar()

    if not uploaded_file:
        st.markdown(
            """
            <div class="section-card">
                <div class="section-header">
                    <div class="section-title">
                        <h2>Envie uma planilha para começar</h2>
                        <p>Assim que o arquivo for carregado, o dashboard será montado automaticamente.</p>
                    </div>
                    <div class="section-chip">Aguardando arquivo</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.info("Faça o upload de uma planilha Excel na barra lateral para visualizar o dashboard.")
        return

    try:
        df = carregar_planilha(uploaded_file)
        validar_planilha(df)
    except ValueError as exc:
        st.error(f"Atenção: {exc}")
        return
    except Exception as exc:
        st.error(f"Erro ao processar a planilha: {exc}")
        return

    with filtros_placeholder.container():
        df_filtrado = aplicar_filtros(df, st.sidebar)

    metricas = calcular_metricas(df_filtrado)
    metricas["dados_filtrados"] = df_filtrado
    metricas["preview_planilha"] = df.head(20)

    st.markdown(
        """
        <div class="section-card" style="padding:16px 20px; margin-top:18px; margin-bottom:10px;">
            <div style="color:#166534; font-weight:600;">✅ Planilha carregada com sucesso.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    mostrar_cards(metricas)
    mostrar_secao_financeira(metricas)
    mostrar_secao_produtos(metricas)
    mostrar_secao_tabelas(metricas)


if __name__ == "__main__":
    main()