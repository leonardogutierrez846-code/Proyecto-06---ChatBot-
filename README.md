# Proyecto RAG con LangChain, Chroma y Gemini

## Descripción
Este proyecto implementa una aplicación de tipo RAG (Retrieval-Augmented Generation) desarrollada en Python utilizando LangChain. El sistema permite responder preguntas en lenguaje natural a partir de un conjunto de documentos previamente cargados.
La aplicación realiza la carga de documentos, su fragmentación en chunks, la generación de embeddings, el almacenamiento en una base de datos vectorial Chroma y la recuperación de información relevante para responder preguntas utilizando un modelo de lenguaje.

## Objetivo
Demostrar la comprensión y aplicación de los conceptos fundamentales relacionados con:
* Large Language Models (LLMs)
* Embeddings
* Bases de datos vectoriales
* Similitud semántica
* Ventana de contexto
* Prompt Engineering
* Patrón RAG (Retrieval-Augmented Generation)

## Tecnologías Utilizadas
* Python 3.13
* LangChain
* ChromaDB
* Hugging Face Embeddings
* Google Gemini API
* python-dotenv
* Sentence Transformers

## Estructura del Proyecto
```text
rag-langchain-proyecto/
│
├── data/
│   ├── documento1.txt
│   ├── documento2.md
│   └── documento3.txt
│
├── chroma_db/
│
├── ingest.py
├── app.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## Carga de Documentos
Se cargan documentos en formato TXT y Markdown utilizando los cargadores de documentos de LangChain.
Documentos utilizados:
* documento1.txt (Python)
* documento2.md (LangChain)
* documento3.txt (ChromaDB)
La carga se realiza mediante:
```python
DirectoryLoader
TextLoader
```

## Fragmentación (Chunking)
Se utilizó:
```python
RecursiveCharacterTextSplitter
```
Configuración:
```python
chunk_size = 500
chunk_overlap = 100
```
### Justificación
Se eligió un tamaño de fragmento de 500 caracteres para mantener suficiente contexto semántico dentro de cada chunk.
Se utilizó un solapamiento de 100 caracteres para evitar la pérdida de información relevante entre fragmentos consecutivos.
Esta configuración permite una mejor recuperación de contexto durante las búsquedas semánticas.

## Generación de Embeddings
Para la generación de embeddings se utilizó el modelo gratuito:
```text
sentence-transformers/all-MiniLM-L6-v2
```
mediante la librería:
```python
HuggingFaceEmbeddings
```
Los embeddings permiten representar cada fragmento de texto como un vector numérico que puede ser comparado semánticamente con una consulta del usuario.

## Base de Datos Vectorial
Se utilizó:
```text
ChromaDB
```
en modo local.
Características:
* Persistencia local de vectores.
* Búsqueda por similitud semántica.
* Integración directa con LangChain.
* No requiere servicios externos.
Los embeddings generados se almacenan dentro de la carpeta:
```text
chroma_db/
```

## Cadena RAG
El flujo implementado es:
1. El usuario realiza una pregunta.
2. Se generan embeddings de la consulta.
3. Chroma recupera los fragmentos más relevantes.
4. Los fragmentos recuperados se utilizan como contexto.
5. El LLM genera una respuesta basada únicamente en dicho contexto.

## Prompt Engineering
Se implementó un prompt de sistema que obliga al modelo a responder únicamente utilizando el contexto recuperado.
Ejemplo:
```text
Responde solo con información del contexto.
No inventes información.
Si la respuesta no se encuentra en el contexto, indica que no encontraste información suficiente.
```

## Interfaz de Consulta
La aplicación utiliza una interfaz de línea de comandos (CLI).
Ejecución:
```bash
python app.py
```
Ejemplo:
```text
Pregunta: ¿Qué es Python?
Respuesta:
Python es un lenguaje de programación interpretado...
```
Además se muestran los fragmentos fuente utilizados para generar la respuesta.

## Manejo de Variables Sensibles
La clave de acceso a Gemini se almacena en un archivo:
```text
.env
```
Ejemplo:
```env
GOOGLE_API_KEY=TU_API_KEY
```
La clave nunca se encuentra escrita directamente dentro del código fuente.

## Instalación
### 1. Clonar repositorio
```bash
git clone URL_DEL_REPOSITORIO
```

### 2. Entrar al proyecto
```bash
cd rag-langchain-proyecto
```

### 3. Crear entorno virtual
```bash
python -m venv venv
```

### 4. Activar entorno virtual
Windows:
```bash
venv\Scripts\activate
```

### 5. Instalar dependencias
```bash
pip install -r requirements.txt
```

## Ejecución
### Crear la base vectorial
```bash
python ingest.py
```

### Ejecutar la aplicación
```bash
python app.py
```

## Plataforma de IA Elegida y Justificación
### Plataforma elegida
Google Gemini API.

### Justificación
Se eligió Gemini debido a:
* Disponibilidad de una capa gratuita.
* Integración oficial con LangChain.
* Facilidad para implementar aplicaciones RAG.
* Disponibilidad de modelos generativos y de embeddings.
* Documentación amplia y actualizada.

### Comparación con otras alternativas
#### OpenAI
Ventajas:
* Excelente calidad de respuesta.
Desventajas:
* Requiere método de pago.
* No dispone de una capa gratuita permanente.

#### Anthropic Claude
Ventajas:
* Buen rendimiento en tareas de razonamiento.
Desventajas:
* Menor disponibilidad gratuita.
* Integración menos utilizada en entornos académicos.

#### Gemini
Ventajas:
* Capa gratuita.
* Fácil integración con LangChain.
* Modelos modernos y eficientes.
Por estas razones se seleccionó Gemini para este proyecto.

### Limitaciones encontradas
Durante las pruebas se presentaron restricciones relacionadas con los límites de cuota de la capa gratuita de Gemini, ocasionando errores temporales de tipo:
```text
429 RESOURCE_EXHAUSTED
```
Sin embargo, la arquitectura RAG y la recuperación de información funcionaron correctamente.

## Pruebas de Funcionamiento
Se realizaron pruebas con preguntas relacionadas con los documentos cargados.
Ejemplos:
1. ¿Qué es Python?
2. ¿Para qué sirve LangChain?
3. ¿Qué es Chroma?
4. ¿Cómo ayuda Chroma en un sistema RAG?
5. ¿Cuál es la capital de Japón?
La última pregunta permite verificar el comportamiento cuando la información no existe dentro de los documentos.

## Conceptos Demostrados
* Embeddings
* Similitud semántica
* Chunking
* Ventana de contexto
* Bases de datos vectoriales
* Prompt Engineering
* LangChain
* Recuperación de información
* Patrón RAG

## Uso de Inteligencia Artificial Durante el Desarrollo
Se utilizó ChatGPT como herramienta de apoyo para:
* Comprender la arquitectura RAG.
* Resolver problemas de configuración.
* Generar ejemplos de código.
* Documentar el proyecto.
Todo el código fue revisado, comprendido y adaptado para cumplir con los requisitos del proyecto.

Durante las pruebas se integró Gemini como LLM, pero se presentaron límites de cuota de la capa gratuita. Por ello se dejó una versión local funcional que recupera y muestra respuestas basadas en los fragmentos obtenidos desde Chroma.