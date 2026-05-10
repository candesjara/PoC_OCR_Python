"""Funciones simples para crear reportes HTML."""

import csv
from html import escape
from pathlib import Path


def leer_csv(ruta_csv):
    """Lee un CSV y devuelve sus filas y campos."""
    ruta_csv = Path(ruta_csv)

    if not ruta_csv.exists():
        return [], []

    with ruta_csv.open("r", newline="", encoding="utf-8") as archivo_csv:
        lector = csv.DictReader(archivo_csv)
        filas = list(lector)
        campos = lector.fieldnames or []

    return filas, campos


def crear_tabla_html(filas, campos):
    """Convierte filas de CSV en una tabla HTML simple."""
    if not campos:
        return "<p>No hay datos para mostrar.</p>"

    encabezados = ""
    for campo in campos:
        encabezados += f"<th>{escape(campo)}</th>"

    cuerpo = ""
    for fila in filas:
        cuerpo += "<tr>"
        for campo in campos:
            cuerpo += f"<td>{escape(fila.get(campo, ''))}</td>"
        cuerpo += "</tr>"

    return f"""
<table>
    <thead>
        <tr>{encabezados}</tr>
    </thead>
    <tbody>
        {cuerpo}
    </tbody>
</table>
"""


def generar_reporte_html(
    ruta_resultados="salidas/resultados.csv",
    ruta_errores="salidas/errores.csv",
    ruta_reporte="salidas/reporte.html",
    total_facturas=None,
):
    """Genera salidas/reporte.html con resumen, resultados y errores."""
    try:
        resultados, campos_resultados = leer_csv(ruta_resultados)
        errores, campos_errores = leer_csv(ruta_errores)

        if total_facturas is None:
            archivos = set()
            for fila in resultados:
                archivos.add(fila.get("archivo", ""))
            for fila in errores:
                archivos.add(fila.get("archivo", ""))
            total_facturas = len([archivo for archivo in archivos if archivo])

        procesadas = 0
        requieren_revision = 0

        for fila in resultados:
            if fila.get("estado") == "procesado":
                procesadas += 1

            revision = fila.get("requiere_revision", "").lower()
            if revision in ("true", "1", "si", "sí"):
                requieren_revision += 1

        archivos_con_error = set()
        for fila in errores:
            if fila.get("archivo"):
                archivos_con_error.add(fila.get("archivo"))

        tabla_resultados = crear_tabla_html(resultados, campos_resultados)
        tabla_errores = crear_tabla_html(errores, campos_errores)

        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Reporte de facturas OCR + Ollama</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 32px;
            color: #222;
            background-color: #fafafa;
        }}

        h1, h2 {{
            color: #1f2937;
        }}

        .resumen {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 12px;
            margin-bottom: 24px;
        }}

        .dato {{
            background-color: white;
            border: 1px solid #ddd;
            padding: 12px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 28px;
            background-color: white;
        }}

        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
            vertical-align: top;
        }}

        th {{
            background-color: #eef2f7;
        }}
    </style>
</head>
<body>
    <h1>Extraccion automatica de datos desde facturas</h1>

    <div class="resumen">
        <div class="dato">Total de facturas encontradas: {total_facturas}</div>
        <div class="dato">Procesadas correctamente: {procesadas}</div>
        <div class="dato">Requieren revision: {requieren_revision}</div>
        <div class="dato">Con error: {len(archivos_con_error)}</div>
    </div>

    <h2>Resultados</h2>
    {tabla_resultados}

    <h2>Errores</h2>
    {tabla_errores}
</body>
</html>
"""

        ruta_reporte = Path(ruta_reporte)
        ruta_reporte.parent.mkdir(parents=True, exist_ok=True)
        ruta_reporte.write_text(html, encoding="utf-8")

        return True
    except Exception as error:
        print(f"Error al generar reporte HTML: {error}")
        return False
