# Automação de Planilha

Script em Python que lê uma planilha de vendas bagunçada (CSV com `;`, datas em dd/mm/aaaa e preços com vírgula) e gera um relatório limpo em Excel.

## O que ele faz

- Limpa e padroniza os dados (datas, preços e totais)
- Gera `relatorio_vendas.xlsx` com 3 abas: **Vendas limpas**, **Total por mês** e **Top produtos**

## Como executar

```bash
pip install pandas openpyxl
python relatorio.py
```

## Autor

**Erasmo Junior** — [GitHub](https://github.com/Erasmo-Jr) · [LinkedIn](https://www.linkedin.com/in/erasmo-junior-b1936a264/)
