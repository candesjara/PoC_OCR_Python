# POC Document AI local para extraccion de datos de facturas con OCR + Ollama

Este proyecto es una prueba de concepto basica de Document AI local para procesar facturas en imagen.

El objetivo es tomar imagenes de facturas, leer su texto con OCR, enviar ese texto a un modelo local con Ollama y generar resultados estructurados en archivos CSV, JSON y HTML.

## 1. Descripcion general

La POC procesa imagenes ubicadas en `dataset/imagenes` y ejecuta este flujo:

```text
dataset/imagenes
-> OCR con Tesseract
-> fallback entre imagen original y preprocesada
-> texto extraido
-> Ollama con modelo local llama3.2
-> JSON estructurado
-> validacion de campos minimos
-> resultados.csv, errores.csv y reporte.html
```

Dos conceptos importantes:

- OCR: significa reconocimiento optico de caracteres. Sirve para leer texto desde una imagen.
- Document AI: va un paso mas alla del OCR. Toma el texto leido y trata de interpretarlo para extraer datos utiles, como numero de factura, proveedor, fecha y total.

Este proyecto no usa servicios en la nube. El OCR se ejecuta con Tesseract instalado en el equipo y la IA se ejecuta localmente con Ollama.

## 2. Objetivo de la POC

El objetivo no es construir un sistema empresarial listo para produccion.

El objetivo es demostrar un flujo basico:

```text
imagen de factura
-> texto
-> datos estructurados
-> reporte
```

La POC permite aprender como se conectan varias piezas:

- procesamiento por lotes de imagenes;
- OCR con Tesseract;
- preprocesamiento suave con OpenCV;
- seleccion automatica entre OCR original y OCR preprocesado;
- analisis con un modelo local en Ollama;
- validacion basica;
- exportacion de resultados;
- generacion de reporte HTML.

## 3. Flujo general del sistema

![Flujo general de la POC](docs/images/document_ai_workflow_pipeline_overview.png)

Pasos del flujo:

1. Dataset / facturas en imagen: las facturas se colocan en `dataset/imagenes`.
2. OCR con fallback: el sistema prueba OCR sobre la imagen original y sobre una version preprocesada suave.
3. Texto extraido: se guarda el mejor texto OCR en `salidas/texto_extraido`.
4. Ollama + modelo local: el texto se envia a Ollama usando el modelo definido en `src/ia_ollama.py`.
5. JSON estructurado: Ollama intenta devolver los datos de la factura en formato JSON.
6. Validacion: el sistema revisa campos minimos y marca si la factura requiere revision.
7. Salidas: se generan archivos CSV, JSON y un reporte HTML.

## 4. Arquitectura del proyecto

![Arquitectura local del proyecto](docs/images/data_processing_workflow_diagram_in_python.png)

Responsabilidad de cada archivo principal:

- `src/main.py`: orquesta todo el proceso.
- `src/preprocesamiento.py`: realiza un preprocesamiento suave opcional con OpenCV.
- `src/ocr.py`: ejecuta Tesseract y aplica fallback entre imagen original y preprocesada.
- `src/ia_ollama.py`: se conecta con Ollama local y solicita JSON estructurado.
- `src/validador.py`: revisa campos minimos de la factura.
- `src/exportador.py`: guarda textos, JSON, resultados CSV y errores CSV.
- `src/reporte.py`: genera el reporte HTML final.

## 5. Estructura de carpetas

Estructura principal del proyecto:

```text
poc-document-ai/
|
|-- dataset/
|   |-- imagenes/
|
|-- docs/
|   |-- images/
|       |-- document_ai_workflow_pipeline_overview.png
|       |-- data_processing_workflow_diagram_in_python.png
|
|-- salidas/
|   |-- imagenes_preprocesadas/
|   |-- texto_extraido/
|   |-- json/
|   |-- resultados.csv
|   |-- errores.csv
|   |-- reporte.html
|
|-- src/
|   |-- main.py
|   |-- preprocesamiento.py
|   |-- ocr.py
|   |-- ia_ollama.py
|   |-- validador.py
|   |-- exportador.py
|   |-- reporte.py
|
|-- requirements.txt
|-- README.md
```

Uso de cada carpeta:

- `dataset/imagenes/`: aqui se copian las imagenes de facturas que se quieren procesar.
- `docs/images/`: aqui van las imagenes usadas por este README.
- `salidas/imagenes_preprocesadas/`: imagenes generadas por el preprocesamiento suave.
- `salidas/texto_extraido/`: archivos `.txt` con el texto OCR elegido.
- `salidas/json/`: respuestas JSON individuales generadas por Ollama.
- `salidas/resultados.csv`: resultados consolidados de todas las facturas.
- `salidas/errores.csv`: errores o advertencias por archivo y etapa.
- `salidas/reporte.html`: reporte visual final.
- `src/`: codigo fuente del proyecto.

## 6. Requisitos previos

Antes de ejecutar el proyecto necesitas:

- Python instalado.
- Tesseract OCR instalado.
- Ollama instalado.
- Modelo `llama3.2` descargado en Ollama.
- Dependencias de Python instaladas.
- Imagenes de facturas en `dataset/imagenes`.

Recomendacion: antes de procesar muchas imagenes, prueba con pocas. Es mas facil detectar errores con 5 o 10 archivos que con miles.

## 7. Instalacion de Python

Se recomienda usar Python 3.10, 3.11 o 3.12.

Algunas librerias pueden fallar con versiones demasiado nuevas de Python. Si algo no instala correctamente, prueba con Python 3.11 o 3.12.

Para verificar tu version:

```powershell
python --version
```

Ejemplo de salida esperada:

```text
Python 3.11.9
```

Si el comando no funciona, Python no esta instalado o no esta agregado al `PATH`.

## 8. Crear entorno virtual

Desde la carpeta raiz del proyecto, en Windows PowerShell:

```powershell
python -m venv venv
```

Activar el entorno:

```powershell
.\venv\Scripts\activate
```

Cuando el entorno esta activo, la consola se ve parecido a esto:

```text
(venv) PS C:\ruta\del\proyecto>
```

En este proyecto, un ejemplo real podria ser:

```text
(venv) PS D:\Proyectos\CUE\POC_OCR_RPA>
```

## 9. Instalar dependencias de Python

Con el entorno virtual activo:

```powershell
pip install -r requirements.txt
```

El archivo `requirements.txt` incluye las dependencias principales:

- `requests`
- `pytesseract`
- `Pillow`
- `opencv-python`

Si aparece un error como `No module named cv2`, instala OpenCV:

```powershell
pip install opencv-python
```

Nota: en Python se importa como `cv2`, pero el paquete se instala como `opencv-python`.

Si aparece `No module named pytesseract`:

```powershell
pip install pytesseract
```

## 10. Instalacion de Tesseract OCR

Tesseract OCR no es una libreria de Python. Es un programa externo que debe instalarse en el sistema operativo.

`pytesseract` solo es un puente entre Python y el programa Tesseract.

### Windows

Pasos generales:

1. Descarga el instalador de Tesseract OCR para Windows.
2. Ejecuta el instalador.
3. Recuerda la ruta de instalacion.
4. Verifica que Tesseract funcione desde PowerShell.

Una ruta comun en Windows es:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

Para verificar la instalacion:

```powershell
tesseract --version
```

Si el comando devuelve una version, Tesseract esta disponible desde la consola.

Si el comando no funciona, probablemente Tesseract no quedo agregado al `PATH`.

En ese caso tienes dos opciones:

1. Agregar `C:\Program Files\Tesseract-OCR` al `PATH` de Windows.
2. Indicar la ruta manualmente.

Puedes definir la ruta en la sesion actual de PowerShell:

```powershell
$env:TESSERACT_CMD="C:\Program Files\Tesseract-OCR\tesseract.exe"
```

Luego ejecuta el proyecto en esa misma terminal:

```powershell
python src/main.py
```

Si alguna vez necesitas fijar la ruta directamente en codigo, el ejemplo seria:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

En este proyecto, `src/ocr.py` intenta usar la variable `TESSERACT_CMD` y tambien revisa rutas comunes de Windows.

## 11. Instalacion de Ollama

Ollama permite ejecutar modelos de lenguaje localmente en tu computador.

Pasos generales:

1. Instala Ollama desde su sitio oficial.
2. Abre Ollama o confirma que el servicio este activo.
3. Verifica que el servidor local responda.

En PowerShell, prueba:

```powershell
Invoke-RestMethod http://127.0.0.1:11434/api/version
```

Debe devolver informacion de version.

Para ver modelos instalados:

```powershell
Invoke-RestMethod http://127.0.0.1:11434/api/tags
```

Si estos comandos fallan, Ollama no esta ejecutandose o el puerto local no esta disponible.

Puedes intentar iniciar Ollama manualmente:

```powershell
ollama serve
```

Deja esa terminal abierta y prueba el proyecto desde otra terminal.

## 12. Descargar el modelo llama3.2

Este proyecto usa por defecto el modelo `llama3.2`.

Para descargarlo:

```powershell
ollama pull llama3.2
```

Para probarlo manualmente:

```powershell
ollama run llama3.2
```

Escribe una pregunta sencilla. Para salir:

```text
/bye
```

El modelo usado por el proyecto esta definido en `src/ia_ollama.py`:

```python
MODELO_OLLAMA = "llama3.2"
```

Si quieres usar otro modelo, cambia esa variable por el nombre de un modelo que tengas instalado en Ollama.

## 13. Preparar las imagenes de facturas

Copia las imagenes de facturas en:

```text
dataset/imagenes
```

Formatos soportados:

- `.jpg`
- `.jpeg`
- `.png`

No es recomendable empezar con miles de imagenes.

Orden sugerido:

1. Primero 5 imagenes.
2. Luego 20 imagenes.
3. Luego 50 imagenes.
4. Finalmente el dataset completo.

Esto facilita revisar si el OCR, Ollama y los archivos de salida estan funcionando bien.

## 14. Ejecutar el proyecto

Desde la carpeta raiz del proyecto:

```powershell
python src/main.py
```

Durante la ejecucion veras mensajes parecidos a:

```text
Procesando batch1-0001.jpg...
OCR usado: ORIGINAL
OK
```

O tambien:

```text
Procesando batch1-0002.jpg...
OCR usado: PREPROCESADA
Requiere revision
```

Si algo falla, el programa intenta continuar con la siguiente imagen y registra el problema en `salidas/errores.csv`.

## 15. Archivos generados

### `salidas/texto_extraido/`

Contiene archivos `.txt` con el texto OCR extraido.

Ejemplo:

```text
salidas/texto_extraido/batch1-0001.txt
```

### `salidas/json/`

Contiene la respuesta estructurada generada por Ollama para cada factura procesada.

Ejemplo:

```text
salidas/json/batch1-0001.json
```

### `salidas/resultados.csv`

Contiene los datos consolidados de todas las facturas procesadas.

Incluye informacion como:

- archivo;
- tipo de documento;
- numero de factura;
- proveedor;
- fecha;
- total;
- metodo OCR usado;
- cantidad de caracteres leidos;
- estado final.

### `salidas/errores.csv`

Contiene errores o advertencias del proceso.

Ejemplos:

- OCR debil;
- Ollama no respondio;
- JSON invalido;
- error general.

### `salidas/reporte.html`

Contiene un reporte visual simple para revisar resultados y errores desde el navegador.

## 16. Campos que intenta extraer

El sistema intenta extraer datos de factura como:

- numero de factura;
- fecha de emision;
- vendedor;
- cliente;
- tax id;
- IBAN;
- totales;
- gross worth;
- VAT;
- net worth.

La estructura exacta depende del JSON solicitado en `src/ia_ollama.py`.

Actualmente el prompt del proyecto trabaja con campos como:

- `tipo_documento`;
- `numero_factura`;
- `proveedor`;
- `nit_o_identificacion`;
- `fecha_emision`;
- `subtotal`;
- `impuesto`;
- `total`;
- `moneda`;
- `concepto_general`;
- `campos_faltantes`;
- `requiere_revision`;
- `observaciones`.

## 17. Explicacion del fallback OCR

El sistema no depende solamente de la imagen preprocesada.

El flujo actual hace:

1. OCR sobre la imagen original.
2. OCR sobre la imagen preprocesada suave.
3. Comparacion de resultados.
4. Seleccion del texto mas conveniente.

Esto existe porque muchas facturas limpias funcionan mejor sin preprocesamiento.

Un preprocesamiento agresivo puede destruir detalles del texto. Por ejemplo, una binarizacion muy fuerte puede eliminar letras pequenas, numeros o lineas del documento.

Por eso el proyecto usa un fallback:

- Prefiere `ORIGINAL` por defecto.
- Usa `PREPROCESADA` solo si mejora claramente el resultado.
- Registra el metodo usado en `salidas/resultados.csv`.

El archivo `src/ocr.py` contiene la funcion:

```python
extraer_texto_con_fallback(ruta_original, ruta_preprocesada=None)
```

Tambien calcula un puntaje simple con:

```python
calcular_puntaje_ocr(texto)
```

Ese puntaje considera caracteres utiles y palabras clave de factura, como:

- `Invoice`;
- `Date of issue`;
- `Seller`;
- `Client`;
- `Tax Id`;
- `ITEMS`;
- `SUMMARY`;
- `Total`;
- `Gross worth`.

## 18. Validacion de resultados

Despues de la extraccion con Ollama, el sistema revisa campos minimos.

Campos minimos sugeridos:

- `numero_factura`;
- `fecha_emision`;
- `proveedor`;
- `total`;
- `tipo_documento`.

En algunos datasets o prompts se podrian usar estructuras mas detalladas, por ejemplo:

- `vendedor.nombre`;
- `cliente.nombre`;
- `totales.gross_worth`.

Si faltan campos importantes, la factura se marca como:

```text
revisar
```

Si todo esta bien, se marca como:

```text
procesado
```

Esta validacion es basica. No reemplaza una revision humana.

## 19. Solucion de problemas

### Error: `No module named cv2`

`cv2` corresponde a OpenCV.

Solucion:

```powershell
pip install opencv-python
```

### Error: `No module named pytesseract`

Solucion:

```powershell
pip install pytesseract
```

### Error: `TesseractNotFoundError`

Significa que Tesseract no esta instalado o no esta en el `PATH`.

Soluciones:

1. Instala Tesseract OCR.
2. Verifica:

```powershell
tesseract --version
```

3. Si no funciona, configura la ruta:

```powershell
$env:TESSERACT_CMD="C:\Program Files\Tesseract-OCR\tesseract.exe"
```

4. Ejecuta de nuevo:

```powershell
python src/main.py
```

### Ollama no responde

Prueba:

```powershell
Invoke-RestMethod http://127.0.0.1:11434/api/version
```

Si falla, intenta iniciar Ollama:

```powershell
ollama serve
```

En otra terminal, vuelve a probar el comando anterior.

### Modelo no encontrado

Si aparece un error indicando que `llama3.2` no existe, ejecuta:

```powershell
ollama pull llama3.2
```

Luego verifica:

```powershell
Invoke-RestMethod http://127.0.0.1:11434/api/tags
```

### OCR devuelve poco texto

Posibles causas:

- imagen borrosa;
- imagen muy pequena;
- mala resolucion;
- documento inclinado;
- archivo corrupto;
- preprocesamiento no adecuado;
- idioma o fuente dificil para Tesseract.

Que revisar:

1. Abre la imagen original en `dataset/imagenes`.
2. Abre la imagen preprocesada en `salidas/imagenes_preprocesadas`.
3. Revisa el archivo `.txt` en `salidas/texto_extraido`.
4. Mira si `resultados.csv` indica `metodo_ocr` como `ORIGINAL` o `PREPROCESADA`.

### El JSON de Ollama falla

Los modelos pueden responder con texto adicional o JSON invalido.

Recomendaciones:

- revisa el prompt en `src/ia_ollama.py`;
- procesa menos imagenes;
- revisa `salidas/errores.csv`;
- prueba manualmente con una sola factura;
- verifica que el OCR haya extraido texto suficiente antes de llamar a Ollama.

## 20. Limitaciones conocidas

Este proyecto tiene limitaciones:

- No garantiza extraccion perfecta.
- No reemplaza revision humana.
- El OCR puede fallar con imagenes de mala calidad.
- Ollama puede devolver datos incompletos o ambiguos.
- El modelo puede generar JSON invalido.
- El sistema esta pensado para una POC academica, no para produccion.
- No se debe confiar ciegamente en los resultados.
- El rendimiento depende del equipo local.
- Procesar muchas imagenes puede tardar bastante.

## 21. Recomendaciones pedagogicas

Este proyecto sirve para demostrar conceptos como:

- OCR;
- Document AI;
- automatizacion por lotes;
- IA local;
- validacion;
- trazabilidad;
- revision humana;
- limitaciones de la automatizacion.

Tambien es util para explicar por que un pipeline de IA no debe quedarse solo con la respuesta del modelo, sino guardar evidencias y errores.

## 22. Proximos pasos

Posibles mejoras futuras:

- Integrar con UiPath.
- Agregar interfaz web.
- Mejorar validacion.
- Comparar contra etiquetas reales del dataset.
- Agregar metricas de acierto.
- Probar modelos visuales.
- Exportar a Excel.
- Subir reporte a una carpeta compartida.
- Registrar resultados en base de datos.
- Agregar pruebas automaticas.
- Permitir seleccionar modelos desde un archivo de configuracion.

## 23. Imagenes del README

Este README referencia dos imagenes:

```text
docs/images/document_ai_workflow_pipeline_overview.png
docs/images/data_processing_workflow_diagram_in_python.png
```

La carpeta ya debe existir:

```text
docs/images/
```

Si las imagenes no existen, el README funcionara, pero se veran enlaces de imagen rotos hasta que copies los archivos correspondientes.

Este proyecto no genera esas imagenes automaticamente.

## 24. Resultado esperado

Despues de ejecutar el proyecto, deberias tener:

- textos OCR en `salidas/texto_extraido`;
- JSON por factura en `salidas/json`;
- resultados consolidados en `salidas/resultados.csv`;
- errores o advertencias en `salidas/errores.csv`;
- reporte visual en `salidas/reporte.html`.

El archivo principal para revisar resultados tabulares es:

```text
salidas/resultados.csv
```

El archivo principal para revisar visualmente es:

```text
salidas/reporte.html
```

## 25. Comandos principales

Resumen de comandos mas usados en Windows PowerShell:

```powershell
python --version
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
tesseract --version
Invoke-RestMethod http://127.0.0.1:11434/api/version
ollama pull llama3.2
python src/main.py
```

Si Tesseract no esta en el `PATH`:

```powershell
$env:TESSERACT_CMD="C:\Program Files\Tesseract-OCR\tesseract.exe"
python src/main.py
```
