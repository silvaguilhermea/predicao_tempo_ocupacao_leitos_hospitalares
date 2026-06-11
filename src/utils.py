"""
utils.py — Funções auxiliares para o projeto de Otimização de Leitos Hospitalares
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def resumo_los(df: pd.DataFrame, col_los='lengthofstay') -> None:
    """Imprime resumo estatístico do tempo de internação."""
    s = df[col_los]
    print(f'Média:   {s.mean():.2f} dias')
    print(f'Mediana: {s.median():.2f} dias')
    print(f'Std:     {s.std():.2f} dias')
    print(f'Min:     {s.min()} dias | Max: {s.max()} dias')
    faixas = pd.cut(s, bins=[0, 3, 7, 9999], labels=['Curta (≤3d)', 'Média (4-7d)', 'Longa (>7d)'])
    print('\nDistribuição por faixa:')
    print(faixas.value_counts().sort_index().to_string())


def avaliar_regressao(y_true, y_pred, nome='Modelo') -> dict:
    """Calcula e imprime métricas de regressão."""
    mae  = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2   = r2_score(y_true, y_pred)
    print(f'[{nome}] MAE={mae:.2f}d | RMSE={rmse:.2f}d | R²={r2:.4f}')
    return {'mae': mae, 'rmse': rmse, 'r2': r2}


def plot_predito_vs_real(y_true, y_pred, nome='Modelo', salvar=None):
    """Scatter plot de valores reais vs. preditos."""
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(y_true, y_pred, alpha=0.2, color='#3498db', s=8)
    lim = [0, max(y_true.max(), y_pred.max()) + 1]
    ax.plot(lim, lim, 'r--', linewidth=2, label='Predição perfeita')
    ax.set_title(f'Real vs. Predito — {nome}', fontweight='bold')
    ax.set_xlabel('Real (dias)')
    ax.set_ylabel('Predito (dias)')
    ax.legend()
    plt.tight_layout()
    if salvar:
        plt.savefig(salvar)
    plt.show()


def impacto_comorbidades(df: pd.DataFrame, comorbidades: list, col_los='lengthofstay') -> pd.DataFrame:
    """Calcula diferença de LoS médio por comorbidade."""
    resultado = []
    for col in comorbidades:
        if col in df.columns:
            media_com = df[df[col] == 1][col_los].mean()
            media_sem = df[df[col] == 0][col_los].mean()
            resultado.append({'Comorbidade': col, 'Com (dias)': round(media_com, 2),
                               'Sem (dias)': round(media_sem, 2),
                               'Diferença (dias)': round(media_com - media_sem, 2)})
    return pd.DataFrame(resultado).sort_values('Diferença (dias)', ascending=False)
