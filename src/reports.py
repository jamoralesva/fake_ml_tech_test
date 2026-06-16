import logging

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd
import seaborn as sns


logger = logging.getLogger(__name__)


def pareto(result: pd.DataFrame, save_path: str):
    """dibuja un diagrama de pareto con los resultados de la clasificación"""

    logger.info(f"generating pareto in location: {save_path}")

    data = pd.DataFrame(result.category.value_counts())
    data["cumpercent"] = (data["count"].cumsum() / data["count"].sum()) * 100

    fig, ax1 = plt.subplots(figsize=(8, 5))

    sns.barplot(
        x="category", y="count", data=data, ax=ax1,
    )
    ax1.set_ylabel("Frecuencia")
    ax1.set_xlabel("Categorías")
    ax1.set_xticklabels(
        ax1.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor"
    )

    ax2 = ax1.twinx()
    sns.lineplot(
        x=data.index,
        y=data["cumpercent"],
        ax=ax2,
        color="crimson",
        marker="o",
        sort=False,
    )

    # Formatear el eje secundario a porcentaje
    ax2.yaxis.set_major_formatter(PercentFormatter())
    ax2.set_ylabel("Porcentaje Acumulado")
    ax2.set_ylim(0, 105)  # Margen superior para el 100%

    plt.title("Diagrama de Pareto (Principio 80/20)", fontsize=14, pad=15)

    fig.savefig(save_path, bbox_inches="tight")
    plt.close()