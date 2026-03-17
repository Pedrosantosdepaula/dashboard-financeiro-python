import pandas as pd


def carregar_planilha(arquivo) -> pd.DataFrame:
    """Lê arquivo Excel e padroniza colunas/tipos básicos."""
    df = pd.read_excel(arquivo, engine="openpyxl")

    # normaliza nomes das colunas
    df.columns = [col.strip().lower() for col in df.columns]

    # remove linhas vazias
    df = df.dropna(how="all")

    # conversões recomendadas
    if "data" in df.columns:
        df["data"] = pd.to_datetime(df["data"], errors="coerce")
    if "valor" in df.columns:
        df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    if "quantidade" in df.columns:
        df["quantidade"] = pd.to_numeric(df["quantidade"], errors="coerce")
    if "tipo" in df.columns:
        df["tipo"] = df["tipo"].astype(str).str.lower().str.strip()

    return df
