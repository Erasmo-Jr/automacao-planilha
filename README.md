# Automação de Planilha

![Automação de Planilha](capa.webp)

Script em Python que lê uma planilha de vendas bagunçada — CSV com separador `;`, datas em `dd/mm/aaaa` e preços com vírgula, do jeito que o Excel brasileiro exporta — e gera um relatório limpo e organizado em Excel.

O projeto nasceu como exemplo do serviço de automação de planilhas que ofereço como freelancer: em vez de gastar horas copiando, colando e somando na mão, o cliente entrega a planilha do jeito que ela está e recebe o relatório pronto.

## O que ele faz

- Lê a planilha de vendas original sem precisar mexer nela.
- Padroniza datas, preços (vírgula para ponto) e calcula o total de cada venda.
- Gera `relatorio_vendas.xlsx` com 3 abas:
  - **Vendas limpas** — todas as vendas organizadas por data, com total por linha.
  - **Total por mês** — quanto foi vendido em cada mês.
  - **Top produtos** — ranking por receita, com unidades vendidas.

## Tecnologias

- **Python**
- **pandas** — leitura, limpeza e agrupamento dos dados
- **openpyxl** — escrita do relatório em Excel

## Como funciona

| Arquivo | O que faz |
|---|---|
| `relatorio.py` | Lê o CSV, limpa os dados, agrupa por mês e por produto e escreve o Excel |
| `vendas_baguncadas.csv` | Planilha de exemplo com 120 vendas, no formato bagunçado |
| `requirements.txt` | Dependências do projeto |

## Como executar

Você precisa do **Python 3.12 ou mais novo**.

```bash
# 1. Clonar o repositório
git clone https://github.com/Erasmo-Jr/automacao-planilha.git
cd automacao-planilha

# 2. Instalar as dependências
pip install -r requirements.txt

# 3. Gerar o relatório
python relatorio.py
```

O arquivo `relatorio_vendas.xlsx` é criado na mesma pasta.

## O que pratiquei neste projeto

- Leitura e limpeza de dados reais com pandas (datas, decimais com vírgula, separador brasileiro).
- Agrupamento e resumo de dados com `groupby`.
- Geração de relatório em Excel com várias abas usando openpyxl.
- Transformar uma tarefa manual repetitiva em um script reutilizável.

## Próximos passos

- Aceitar arquivos `.xlsx` de entrada, além de CSV.
- Adicionar gráfico de vendas por mês no relatório.
- Interface simples para escolher o arquivo sem usar o terminal.

## Autor

**Erasmo Junior**

- GitHub: [Erasmo-Jr](https://github.com/Erasmo-Jr)
- LinkedIn: [erasmo-junior](https://www.linkedin.com/in/erasmo-junior-b1936a264/)
