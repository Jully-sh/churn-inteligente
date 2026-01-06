import os
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from ia_insights import gerar_insight_churn

# ===============================
# 1. BASE DE DADOS
# ===============================
np.random.seed(42)

dados = pd.DataFrame({
    "cliente": [f"Cliente_{i}" for i in range(1, 51)],
    "valor_medio_compra": np.random.randint(100, 5000, 50),
    "frequencia_compras": np.random.randint(1, 20, 50),
    "tempo_relacionamento": np.random.randint(1, 48, 50),
    "dias_sem_comprar": np.random.randint(1, 120, 50)
})

dados["churn"] = np.where(
    (dados["frequencia_compras"] < 5) &
    (dados["dias_sem_comprar"] > 60),
    1,
    0
)

# ===============================
# 2. MODELO
# ===============================
X = dados[[
    "valor_medio_compra",
    "frequencia_compras",
    "tempo_relacionamento",
    "dias_sem_comprar"
]]
y = dados["churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

modelo = LogisticRegression()
modelo.fit(X_train, y_train)

# ===============================
# 3. IMPORTÂNCIA DAS VARIÁVEIS (EM %)
# ===============================
impactos = abs(modelo.coef_[0])
impactos_percentuais = (impactos / impactos.sum()) * 100

importancias = pd.DataFrame({
    "Variável": X.columns,
    "Influência (%)": impactos_percentuais.round(0).astype(int)
}).sort_values("Influência (%)", ascending=False)

# ===============================
# 4. CLIENTE EXEMPLO
# ===============================
cliente_exemplo = X_test.iloc[0]
prob = modelo.predict_proba(cliente_exemplo.to_frame().T)[0][1]

# ===============================
# 5. INSIGHT IA
# ===============================
insight = gerar_insight_churn(
    dados_cliente=cliente_exemplo,
    probabilidade=prob,
    pesos_variaveis=importancias.to_string(index=False)
)

# ===============================
# 6. GERAR PDF EXECUTIVO (CORRETO)
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
arquivo_pdf = os.path.join(BASE_DIR, "relatorio_churn_executivo.pdf")

styles = getSampleStyleSheet()
story = []

doc = SimpleDocTemplate(
    arquivo_pdf,
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=50,
    bottomMargin=50
)

story.append(Paragraph("<b>Relatório Executivo de Churn</b>", styles["Title"]))
story.append(Spacer(1, 20))

story.append(Paragraph(
    "Este relatório apresenta uma análise inteligente de risco de churn "
    "utilizando Machine Learning e Inteligência Artificial.",
    styles["Normal"]
))
story.append(Spacer(1, 15))

story.append(Paragraph("<b>Dados do Cliente</b>", styles["Heading2"]))

story.append(Paragraph(
    f"""
    Valor médio de compra: R$ {cliente_exemplo['valor_medio_compra']}<br/>
    Frequência de compras: {cliente_exemplo['frequencia_compras']}<br/>
    Tempo de relacionamento: {cliente_exemplo['tempo_relacionamento']} meses<br/>
    Dias sem comprar: {cliente_exemplo['dias_sem_comprar']}<br/>
    <b>Probabilidade de churn:</b> {prob*100:.1f}%
    """,
    styles["Normal"]
))

story.append(Spacer(1, 15))
story.append(Paragraph("<b>Principais Fatores de Influência</b>", styles["Heading2"]))

for _, row in importancias.iterrows():
    story.append(Paragraph(
        f"{row['Variável']}: {row['Influência (%)']}%",
        styles["Normal"]
    ))

story.append(Spacer(1, 20))
story.append(Paragraph("<b>Insight Executivo (IA)</b>", styles["Heading2"]))
story.append(Paragraph(insight.replace("\n", "<br/>"), styles["Normal"]))

doc.build(story)

print(f"\n📄 PDF GERADO COM SUCESSO EM:\n{arquivo_pdf}")
