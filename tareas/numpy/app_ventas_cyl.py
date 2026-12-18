import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# --- Configuración de la página ---
st.set_page_config(
    page_title="Dashboard 4D - Ventas CyL",
    page_icon="📊",
    layout="wide",
)

# --- Carga de datos desde CSV real ---
@st.cache_data
def cargar_datos_desde_csv(archivo_o_ruta, top_n: int = 10):
    df = pd.read_csv(archivo_o_ruta, encoding="utf-8")

    # Asegurar columnas anio y dia si viene la columna fecha
    if "fecha" in df.columns and ("anio" not in df.columns or "dia" not in df.columns):
        df["fecha"] = pd.to_datetime(df["fecha"])
        df["anio"] = df["fecha"].dt.year
        df["dia"] = df["fecha"].dt.dayofyear

    # Seleccionar los top_n productos con más ventas totales
    top_productos = (
        df.groupby("producto")["unidades"]
        .sum()
        .nlargest(top_n)
        .index.tolist()
    )
    df = df[df["producto"].isin(top_productos)].copy()

    # Definir ejes dinámicamente
    anios = sorted(df["anio"].unique().tolist())
    provincias = sorted(df["provincia"].unique().tolist())
    dias = list(range(1, 366))  # 1..365

    # Agregar y reindexar con MultiIndex para rellenar huecos con 0
    df_agg = (
        df.groupby(["anio", "dia", "provincia", "producto"], as_index=False)["unidades"]
        .sum()
    )
    indice_completo = pd.MultiIndex.from_product(
        [anios, dias, provincias, top_productos],
        names=["anio", "dia", "provincia", "producto"],
    )
    serie_4d = (
        df_agg.set_index(["anio", "dia", "provincia", "producto"])["unidades"]
        .reindex(indice_completo, fill_value=0)
    )

    ventas_4d = serie_4d.to_numpy().reshape(
        len(anios), len(dias), len(provincias), len(top_productos)
    )
    return ventas_4d, anios, dias, provincias, top_productos


# --- Barra lateral: Carga de archivo y filtros ---
st.sidebar.header("📂 Fuente de datos")
archivo_subido = st.sidebar.file_uploader(
    "Sube tu CSV (opcional)", type=["csv"],
    help="Si no subes ninguno, se usará 'ventas_cyl_completas.csv'."
)
fuente = archivo_subido if archivo_subido is not None else "ventas_cyl_completas.csv"

try:
    ventas_4d, ANIOS, DIAS, PROVINCIAS, PRODUCTOS = cargar_datos_desde_csv(fuente, top_n=10)
except FileNotFoundError:
    st.error("No se encontró 'ventas_cyl_completas.csv'. Sube un CSV en la barra lateral o colócalo en la misma carpeta.")
    st.stop()

NUM_DIAS = len(DIAS)
paleta = ["#1d4ed8", "#10b981", "#f59e0b", "#8b5cf6", "#ec4899", "#06b6d4", "#ef4444"]
COLORES_ANIOS = {anio: paleta[i % len(paleta)] for i, anio in enumerate(ANIOS)}

st.sidebar.header("🎛️ Filtros de exploración")

sel_anios = st.sidebar.multiselect("Dim 1 · Años", options=ANIOS, default=ANIOS)
rango_dias = st.sidebar.slider("Dim 2 · Rango de días del año", min_value=1, max_value=NUM_DIAS, value=(1, NUM_DIAS))
ventana_mm = st.sidebar.slider("Suavizado (media móvil en días)", min_value=1, max_value=30, value=14)
sel_provincias = st.sidebar.multiselect("Dim 3 · Provincias", options=PROVINCIAS, default=PROVINCIAS)
sel_productos = st.sidebar.multiselect("Dim 4 · Productos (Top 10)", options=PRODUCTOS, default=PRODUCTOS)

if not sel_anios or not sel_provincias or not sel_productos:
    st.warning("Selecciona al menos un año, una provincia y un producto en la barra lateral.")
    st.stop()

# --- Recorte dinámico (slicing) de la matriz 4D ---
idx_anios = [ANIOS.index(a) for a in sel_anios]
idx_prov = [PROVINCIAS.index(p) for p in sel_provincias]
idx_prod = [PRODUCTOS.index(p) for p in sel_productos]

sub_4d = ventas_4d[np.ix_(idx_anios, range(rango_dias[0] - 1, rango_dias[1]), idx_prov, idx_prod)]
dias_eje = list(range(rango_dias[0], rango_dias[1] + 1))

# --- Encabezado ---
st.title("📊 Exploración Interactiva de la Matriz 4D (Castilla y León)")
st.caption(
    f"Estructura filtrada: **{len(sel_anios)}** Años × **{len(dias_eje)}** Días × "
    f"**{len(sel_provincias)}** Provincias × **{len(sel_productos)}** Productos | "
    f"**{sub_4d.size:,}** registros activos"
)

# --- KPIs superiores ---
k1, k2, k3, k4 = st.columns(4)
k1.metric("Unidades totales", f"{sub_4d.sum():,}")
k2.metric("Promedio por registro", f"{sub_4d.mean():.2f}")
k3.metric("Media diaria agregada", f"{sub_4d.sum(axis=(2, 3)).mean():,.0f}")
k4.metric("Máximo en un día (total)", f"{sub_4d.sum(axis=(2, 3)).max():,}")

st.divider()

# --- FILA 1: Dimensión 1 (Años) + Dimensión 2 (Días) ---
c1, c2 = st.columns([1, 2])

with c1:
    tot_anios = sub_4d.sum(axis=(1, 2, 3))
    df_anios = pd.DataFrame({"Año": [str(a) for a in sel_anios], "Unidades": tot_anios})
    fig1 = px.bar(
        df_anios,
        x="Año",
        y="Unidades",
        color="Año",
        color_discrete_map={str(k): v for k, v in COLORES_ANIOS.items()},
        text_auto=",",
        title="DIM 1 · Ventas totales por Año",
    )
    fig1.update_layout(showlegend=False, height=360, margin=dict(t=45, b=20, l=20, r=20))
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    fig2 = go.Figure()
    diarias_anio = sub_4d.sum(axis=(2, 3))
    for i, anio in enumerate(sel_anios):
        serie = pd.Series(diarias_anio[i]).rolling(window=ventana_mm, min_periods=1).mean()
        fig2.add_trace(
            go.Scatter(
                x=dias_eje,
                y=serie,
                mode="lines",
                name=f"Año {anio}",
                line=dict(color=COLORES_ANIOS[anio], width=1.8),
            )
        )
    fig2.update_layout(
        title=f"DIM 2 · Evolución diaria agregada (Media móvil {ventana_mm} días)",
        xaxis_title="Día del año",
        yaxis_title="Unidades diarias",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=360,
        margin=dict(t=60, b=20, l=20, r=20),
    )
    st.plotly_chart(fig2, use_container_width=True)

# --- FILA 2: Dimensión 3 (Provincias) + Dimensión 4 (Productos) + Heatmap D3xD4 ---
c3, c4, c5 = st.columns([1, 1, 1.3])

with c3:
    tot_prov = sub_4d.sum(axis=(0, 1, 3))
    df_prov = (
        pd.DataFrame({"Provincia": sel_provincias, "Unidades": tot_prov})
        .sort_values("Unidades", ascending=True)
    )
    fig3 = px.bar(
        df_prov,
        x="Unidades",
        y="Provincia",
        orientation="h",
        text_auto=",",
        color_discrete_sequence=["#1e6091"],
        title="DIM 3 · Provincias",
    )
    fig3.update_layout(height=360, margin=dict(t=45, b=20, l=20, r=20))
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    tot_prod = sub_4d.sum(axis=(0, 1, 2))
    df_prod = pd.DataFrame({"Producto": sel_productos, "Unidades": tot_prod})
    fig4 = px.bar(
        df_prod,
        x="Producto",
        y="Unidades",
        color="Producto",
        text_auto=",",
        title="DIM 4 · Productos (Top 10)",
    )
    fig4.update_layout(showlegend=False, height=360, margin=dict(t=45, b=20, l=20, r=20))
    st.plotly_chart(fig4, use_container_width=True)

with c5:
    inter_prov_prod = sub_4d.mean(axis=(0, 1))
    fig5 = px.imshow(
        inter_prov_prod,
        x=sel_productos,
        y=sel_provincias,
        text_auto=".1f",
        color_continuous_scale="YlGnBu",
        aspect="auto",
        title="INTERACCIÓN D3 × D4 · Promedio diario",
    )
    fig5.update_layout(height=360, margin=dict(t=45, b=20, l=20, r=20))
    st.plotly_chart(fig5, use_container_width=True)

# --- FILA 3: Vista integrada (Años x Provincias) + Explorador / Exportación ---
c6, c7 = st.columns([2, 1])

with c6:
    inter_anio_prov = sub_4d.sum(axis=3).mean(axis=1)
    fig6 = px.imshow(
        inter_anio_prov,
        x=sel_provincias,
        y=[f"Año {a}" for a in sel_anios],
        text_auto=".1f",
        color_continuous_scale="Blues",
        aspect="auto",
        title="VISTA INTEGRADA (4D) · Años × Provincias (suma diaria promedio)",
    )
    fig6.update_layout(height=280, margin=dict(t=45, b=20, l=20, r=20))
    st.plotly_chart(fig6, use_container_width=True)

with c7:
    st.subheader("🔎 Consultar celda y exportar")
    st.markdown(
        "Puedes inspeccionar el valor exacto o descargar la tabla agregada "
        "con los filtros actuales."
    )
    df_export = pd.DataFrame(
        inter_anio_prov,
        index=[f"Año {a}" for a in sel_anios],
        columns=sel_provincias,
    ).round(2)
    st.dataframe(df_export, use_container_width=True)
    st.download_button(
        label="⬇️ Descargar vista (CSV)",
        data=df_export.to_csv(encoding="utf-8").encode("utf-8"),
        file_name="resumen_filtrado_cyl.csv",
        mime="text/csv",
        use_container_width=True,
    )
