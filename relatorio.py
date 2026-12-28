"""Lê uma planilha de vendas bagunçada e gera relatório limpo em Excel."""
import pandas as pd

def gerar_relatorio(entrada="vendas_baguncadas.csv", saida="relatorio_vendas.xlsx"):
    df = pd.read_csv(entrada, sep=";")
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["preco_unitario"] = df["preco_unitario"].astype(str).str.replace(",", ".").astype(float)
    df["total"] = df["quantidade"] * df["preco_unitario"]
    df["mes"] = df["data"].dt.strftime("%Y-%m")

    por_mes = df.groupby("mes")["total"].sum().round(2).rename("total_vendido")
    top_produtos = (df.groupby("produto")
                      .agg(unidades=("quantidade", "sum"), receita=("total", "sum"))
                      .sort_values("receita", ascending=False).round(2))

    with pd.ExcelWriter(saida, engine="openpyxl") as writer:
        df.sort_values("data").to_excel(writer, sheet_name="Vendas limpas", index=False)
        por_mes.to_excel(writer, sheet_name="Total por mês")
        top_produtos.to_excel(writer, sheet_name="Top produtos")
    print(f"Relatório gerado: {saida}")
    print(por_mes)
    print(top_produtos)

if __name__ == "__main__":
    gerar_relatorio()
