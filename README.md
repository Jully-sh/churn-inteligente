# 📊 Churn Inteligente com IA

Projeto de **análise preditiva de churn** que combina **Machine Learning** e **Inteligência Artificial** para identificar clientes com risco de cancelamento e gerar **insights executivos em linguagem de negócio**.

O objetivo é apoiar gestores na **tomada de decisão**, indo além de números técnicos.

---

## 🚀 Visão Geral do Projeto

O projeto segue um fluxo real de mercado:

1️⃣ Utiliza dados históricos de clientes  
2️⃣ Treina um modelo de Machine Learning para aprender padrões de churn  
3️⃣ Calcula a probabilidade de cancelamento de um cliente  
4️⃣ Usa IA (OpenAI) para explicar o risco em linguagem executiva  
5️⃣ Gera automaticamente um **PDF executivo** para gestores  

---

## 🧠 Tecnologias Utilizadas

- Python  
- Pandas & NumPy  
- Scikit-learn (Regressão Logística)  
- OpenAI API (Insights em linguagem natural)  
- ReportLab (Geração de PDF executivo)  
- Git & GitHub  

---

## 📂 Estrutura do Projeto

churn_inteligente/
│
├── churn_model.py # Modelo de churn + geração do PDF
├── ia_insights.py # Geração de insights usando IA
├── relatorio_churn_executivo.pdf # Relatório final para gestores
├── requirements.txt # Bibliotecas do projeto
├── .gitignore # Arquivos ignorados pelo Git
└── README.md # Documentação do projeto

yaml
Copiar código

---

## 📊 Como o Modelo Funciona

- O modelo aprende padrões de clientes que **saíram (churn)** e **ficaram**
- Avalia variáveis como:
  - Valor médio de compra
  - Frequência de compras
  - Tempo de relacionamento
  - Dias sem comprar
- Retorna a **probabilidade de churn**
- A IA interpreta os resultados e gera recomendações estratégicas

---

## 📄 Relatório Executivo

O projeto gera automaticamente um **PDF executivo**, contendo:

- Dados do cliente analisado  
- Probabilidade de churn (em %)  
- Principais fatores de risco  
- Insight estratégico gerado por IA  
- Sugestão de ação para a empresa  

📌 Ideal para apresentação a gestores e stakeholders.

---

## 🔐 Segurança da API

A chave da OpenAI **não é versionada** no projeto.

Ela é carregada via variável de ambiente:

```bash
OPENAI_API_KEY=your_api_key_here
▶️ Como Executar o Projeto
bash
Copiar código
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente
# Windows
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Executar o projeto
python churn_model.py