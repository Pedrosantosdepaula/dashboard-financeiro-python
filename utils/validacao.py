from typing import Iterable

REQUIRED_COLUMNS = [
    "data",
    "produto",
    "tipo",
    "valor",
    "quantidade",
    "categoria",
]

TIPO_PERMITIDO = {"entrada", "saida"}


def validar_colunas(df_columns: Iterable[str]):
    faltantes = [col for col in REQUIRED_COLUMNS if col not in df_columns]
    if faltantes:
        raise ValueError(
            "A planilha enviada não possui todas as colunas obrigatórias: "
            + ", ".join(faltantes)
        )


def validar_tipo(df):
    if "tipo" not in df.columns:
        return
    invalidos = df.loc[~df["tipo"].isin(TIPO_PERMITIDO), "tipo"].dropna().unique()
    if len(invalidos) > 0:
        raise ValueError(
            "Valores inválidos na coluna 'tipo'. Utilize apenas 'entrada' ou 'saida'. "
            f"Encontrados: {', '.join(invalidos)}"
        )


def validar_planilha(df):
    validar_colunas(df.columns)
    validar_tipo(df)

    if df["data"].isna().any():
        raise ValueError("Existem datas inválidas ou vazias. Corrija a coluna 'data'.")
    if df["valor"].isna().any():
        raise ValueError("Existem valores inválidos na coluna 'valor'.")
    if df["quantidade"].isna().any():
        raise ValueError("Existem valores inválidos na coluna 'quantidade'.")
