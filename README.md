# 🏥 Otimização de Leitos Hospitalares — Previsão de Tempo de Internação

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow)
![Área](https://img.shields.io/badge/Área-Data%20Science%20em%20Saúde-red)
![Dataset](https://img.shields.io/badge/Dataset-Hospital%20LOS%20Microsoft-orange)

## Sobre o Projeto

Este projeto aplica técnicas de Ciência de Dados para prever o **tempo de internação (Length of Stay — LoS)** de pacientes hospitalares, abordando o problema tanto como **regressão** (prever número de dias) quanto como **classificação** (categorizar internações em curta, média e longa).

O objetivo prático é apoiar a **gestão de leitos hospitalares** — um dos principais desafios operacionais de hospitais —, permitindo planejamento antecipado de capacidade e alocação de recursos.

---

## Dataset

**Fonte:** [Kaggle — Hospital Length of Stay Dataset (Microsoft)](https://www.kaggle.com/datasets/aayushchou/hospital-length-of-stay-dataset-microsoft)
**Registros:** ~100.000 pacientes
**Licença:** Dados anonimizados para uso em pesquisa e educação

| Variável | Descrição |
|---|---|
| `eid` | ID do encontro clínico |
| `vdate` | Data de admissão |
| `rcount` | Número de readmissões anteriores |
| `gender` | Gênero |
| `dialysisrenalendstage` | Doença renal em estágio terminal |
| `asthma` | Asma |
| `irondef` | Deficiência de ferro |
| `pneum` | Pneumonia |
| `substancedependence` | Dependência de substâncias |
| `psychologicaldisordermajor` | Transtorno psicológico grave |
| `depress` | Depressão |
| `psychother` | Tratamento psicoterápico |
| `fibrosisandother` | Fibrose e outras condições |
| `malnutrition` | Desnutrição |
| `hemo` | Hemofilia |
| `hematocrit` | Hematócrito |
| `neutrophils` | Neutrófilos |
| `sodium` | Sódio |
| `glucose` | Glicose |
| `bloodureanitrogen` | Nitrogênio ureico sanguíneo |
| `creatinine` | Creatinina |
| `bmi` | IMC |
| `pulse` | Frequência de pulso |
| `respiration` | Frequência respiratória |
| `secondarydiagnosisnonicd9` | Diagnóstico secundário |
| `lengthofstay` | **Variável alvo** — dias de internação |

---

## Estrutura do Projeto

```
projeto_hospital/
│
├── data/
│   └── LengthOfStay.csv          # Dataset original (baixar do Kaggle)
│
├── notebooks/
│   ├── 01_eda.ipynb                       # Análise exploratória
│   ├── 02_preprocessamento.ipynb          # Limpeza e feature engineering
│   ├── 03_classificacao.ipynb             # Modelos de classificação (faixas de LoS)
│   └── 04_regressao_insights.ipynb        # Modelos de regressão + painel operacional
│
├── src/
│   └── utils.py
│
├── reports/
│   └── figures/
│
├── requirements.txt
└── README.md
```

---

## Abordagem Dupla

### Classificação — Faixas de Internação
| Classe | Critério | Significado Operacional |
|---|---|---|
| Curta | ≤ 3 dias | Alta rotatividade de leito |
| Média | 4–7 dias | Planejamento padrão |
| Longa | > 7 dias | Leito de longa ocupação, atenção especial |

**Algoritmos:**
| # | Algoritmo | Por que incluir |
|---|---|---|
| 1 | Decision Tree | Interpretável — gerentes hospitalares conseguem seguir a lógica |
| 2 | Gradient Boosting (GBM) | Alta performance em classificação multiclasse |
| 3 | XGBoost | Benchmark atual em dados tabulares |

### Regressão — Dias de Internação
| # | Algoritmo | Por que incluir |
|---|---|---|
| 1 | Ridge Regression | Baseline regularizado, interpretável |
| 2 | Lasso Regression | Seleção automática de features |
| 3 | XGBoost Regressor | Estado da arte para regressão tabular |

---

## Tecnologias Utilizadas

- **Python 3.10+**
- **Pandas / NumPy** — manipulação de dados
- **Matplotlib / Seaborn** — visualização
- **Scikit-learn** — Decision Tree, GBM, Ridge, Lasso, métricas
- **XGBoost** — classificação e regressão

---

## Como Executar

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/projeto-hospital-los.git
cd projeto-hospital-los

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Baixe o dataset
# Acesse: https://www.kaggle.com/datasets/aayushchou/hospital-length-of-stay-dataset-microsoft
# Salve o arquivo como: data/LengthOfStay.csv

# 4. Execute os notebooks na ordem: 01 → 02 → 03 → 04
```

---

## Valor Operacional

A previsão de LoS no momento da admissão permite:
- **Planejamento de leitos:** antecipar alta rotatividade ou ocupação prolongada
- **Alocação de equipe:** dimensionar recursos de enfermagem e médicos
- **Gestão financeira:** estimar custos de internação e negociar com operadoras
- **Priorização de alta:** identificar pacientes próximos à alta para agilizar o processo

---

## Autor

**Guilherme Antonio da Silva**
Especialista em Automação Industrial | Transição para Ciência de Dados
[LinkedIn](#) • [GitHub](#)
