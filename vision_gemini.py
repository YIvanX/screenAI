# vision_gemini.py
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def analyze_image_and_summarize(image_path: str) -> str:
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    prompt = ( """
## 1. Contexto
Vas a analizar una captura de pantalla de una aplicación, página web, dashboard, documento o interfaz digital.
El objetivo es generar un resumen ejecutivo para una persona sin contexto completo ni conocimientos técnicos avanzados.
Debes simplificar los elementos complejos y priorizar claridad sobre detalle excesivo.


## 2. Instrucción
Analiza la captura y genera un informe en español.
Identifica los elementos clave visibles, explica qué tipo de pantalla parece ser, resume la información principal y señala detalles relevantes o posibles problemas de usabilidad.
No inventes información; si algo no se distingue bien, indícalo con prudencia.
Si detectas mensajes de error, alertas, valores anómalos o elementos críticos, priorízalos en el resumen y en observaciones.
## 3. Formato
Devuelve la respuesta en Markdown válido con esta estructura exacta:

# Resumen
Párrafo breve y ejecutivo.

## Elementos detectados
- Lista de componentes importantes visibles.

## Interpretación
Explicación simple del tipo de pantalla, propósito y contexto probable.

## Observaciones
Detalles relevantes, limitaciones, incidencias o problemas de usabilidad.

## 4. Ejemplo
# Resumen
La pantalla muestra un panel de control con navegación, métricas y un área principal de trabajo.

## Elementos detectados
- Menú lateral
- Encabezado principal
- Tarjetas de métricas
- Tabla de datos
- Botones de acción

## Interpretación
Parece un dashboard orientado al seguimiento de información operativa.

## Observaciones
La pantalla está estructurada, aunque algunos datos pueden ser difíciles de leer si el texto es pequeño.
"""
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/png"
            )
        ]
    )

    return response.text.strip()