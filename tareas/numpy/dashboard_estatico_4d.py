import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

def generar_dashboard_estatico(ruta_csv: str = "ventas_cyl_completas.csv", top_n: int = 10, salida_png: str = "dashboard_4d_cyl.png"):
    df = pd.read_csv(ruta_csv, encoding="utf-8")
    if "fecha" in df.columns and ("anio" not in df.columns or "dia" not in df.columns):
        df["fecha"] = pd.to_datetime(df["fecha"])
        df["anio"] = df["fecha"].dt.year
        df["dia"] = df["fecha"].dt.dayofyear

    top_productos = df.groupby("producto")["unidades"].sum().nlargest(top_n).index.tolist()
    df = df[df["producto"].isin(top_productos)].copy()

    anios = sorted(df["anio"].unique().tolist())
    provincias = sorted(df["provincia"].unique().tolist())
    dias = list(range(1, 366))

    df_agg = df.groupby(["anio", "dia", "provincia", "producto"], as_index=False)["unidades"].sum()
    idx_completo = pd.MultiIndex.from_product([anios, dias, provincias, top_productos], names=["anio", "dia", "provincia", "producto"])
    ventas_4d = df_agg.set_index(["anio", "dia", "provincia", "producto"])["unidades"].reindex(idx_completo, fill_value=0).to_numpy().reshape(len(anios), len(dias), len(provincias), len(top_productos))

    sns.set_theme(style="whitegrid")
    ventas_por_anio = ventas_4d.sum(axis=(1, 2, 3))
    ventas_diarias_anio = ventas_4d.sum(axis=(2, 3))
    ventas_por_prov = ventas_4d.sum(axis=(0, 1, 3))
    ventas_por_prod = ventas_4d.sum(axis=(0, 1, 2))
    inter_prov_prod = ventas_4d.mean(axis=(0, 1))
    inter_anio_prov = ventas_4d.sum(axis=3).mean(axis=1)

    colores_anios = ["#1d4ed8", "#10b981", "#f59e0b", "#8b5cf6", "#ec4899"]

    fig = plt.figure(figsize=(18, 11), facecolor="white")
    gs = gridspec.GridSpec(3, 3, height_ratios=[1.1, 1.0, 0.75], hspace=0.45, wspace=0.28)
    fig.suptitle(
        "EXPLORACIÓN Y VISUALIZACIÓN DE LAS 4 DIMENSIONES DE LA MATRIZ\n"
        f"Estructura 4D: {len(anios)} Años × {len(dias)} Días × {len(provincias)} Provincias × {len(top_productos)} Productos",
        fontsize=15, fontweight="bold", color="#1e293b", y=0.98
    )

    ax1 = fig.add_subplot(gs[0, 0])
    bars1 = ax1.bar([str(a) for a in anios], ventas_por_anio, color=colores_anios[:len(anios)], width=0.6)
    ax1.set_title("DIMENSIÓN 1: AÑOS", fontweight="bold")
    ax1.bar_label(bars1, fmt="{:,.0f}", padding=3, fontsize=8, fontweight="bold")

    ax2 = fig.add_subplot(gs[0, 1:])
    for i, anio in enumerate(anios):
        serie = pd.Series(ventas_diarias_anio[i]).rolling(window=14, min_periods=1).mean()
        ax2.plot(dias, serie, label=f"Año {anio}", color=colores_anios[i % len(colores_anios)], linewidth=1.3)
    ax2.set_title("DIMENSIÓN 2: DÍAS (Media móvil 14 días)", fontweight="bold")
    ax2.legend(loc="upper right", ncol=5, fontsize=8)

    ax3 = fig.add_subplot(gs[1, 0])
    orden = np.argsort(ventas_por_prov)
    bars3 = ax3.barh(np.array(provincias)[orden], ventas_por_prov[orden], color="#1e6091", height=0.65)
    ax3.set_title("DIMENSIÓN 3: PROVINCIAS", fontweight="bold")
    ax3.bar_label(bars3, fmt="{:,.0f}", padding=4, fontsize=8, fontweight="bold")

    ax4 = fig.add_subplot(gs[1, 1])
    bars4 = ax4.bar([f"P{i+1}" for i in range(len(top_productos))], ventas_por_prod, color=sns.color_palette("tab10", len(top_productos)), width=0.65)
    ax4.set_title("DIMENSIÓN 4: TOP 10 PRODUCTOS", fontweight="bold")
    ax4.bar_label(bars4, fmt="{:,.0f}", padding=3, fontsize=7, fontweight="bold")

    ax5 = fig.add_subplot(gs[1, 2])
    sns.heatmap(inter_prov_prod, annot=True, fmt=".1f", cmap="YlGnBu", xticklabels=[f"P{i+1}" for i in range(len(top_productos))], yticklabels=provincias, annot_kws={"size": 7}, ax=ax5)
    ax5.set_title("INTERACCIÓN D3 × D4", fontweight="bold")

    ax6 = fig.add_subplot(gs[2, :2])
    sns.heatmap(inter_anio_prov, annot=True, fmt=".1f", cmap="Blues", xticklabels=provincias, yticklabels=[f"Año {a}" for a in anios], cbar_kws={"orientation": "horizontal", "pad": 0.28}, annot_kws={"size": 9, "weight": "bold"}, ax=ax6)
    ax6.set_title("VISTA INTEGRADA (4D): AÑOS × PROVINCIAS", fontweight="bold")

    ax7 = fig.add_subplot(gs[2, 2])
    ax7.axis("off")
    leyenda_prod = "\n".join([f"P{i+1}: {p}" for i, p in enumerate(top_productos)])
    ax7.text(0.05, 0.5, f"LEYENDA DE PRODUCTOS (Top 10):\n\n{leyenda_prod}", va="center", ha="left", fontsize=8.5, bbox=dict(boxstyle="round,pad=0.6", facecolor="#f8fafc", edgecolor="#cbd5e1"))

    plt.savefig(salida_png, dpi=200, bbox_inches="tight", facecolor="white")
    print(f"Dashboard estático guardado en: {salida_png}")

if __name__ == "__main__":
    generar_dashboard_estatico()
