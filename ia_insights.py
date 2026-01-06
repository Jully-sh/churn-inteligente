import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def gerar_insight_churn(dados_cliente, probabilidade, pesos_variaveis):
    """
    Gera um insight executivo sobre risco de churn usando IA (OpenAI)
    """

    prompt = f"""
Você é um analista sênior de dados especializado em retenção de clientes.

Explique para um gestor, em linguagem simples e executiva, o risco de churn
do cliente abaixo.

Dados do cliente:
- Valor médio de compra: R$ {dados_cliente['valor_medio_compra']}
- Frequência de compras: {dados_cliente['frequencia_compras']}
- Tempo de relacionamento: {dados_cliente['tempo_relacionamento']} meses
- Dias sem comprar: {dados_cliente['dias_sem_comprar']}

Probabilidade de churn estimada pelo modelo: {probabilidade*100:.1f}%

Importância das variáveis no modelo:
{pesos_variaveis}

Explique:
1) Se o risco é alto, médio ou baixo
2) Quais fatores mais influenciam esse risco
3) Qual ação a empresa deve tomar
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você gera insights estratégicos para gestores."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content
