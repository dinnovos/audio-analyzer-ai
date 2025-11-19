# 🎙️ Audio Analyzer AI

Aplicación web desarrollada con **Streamlit**, **LangChain** y **OpenAI** para transcribir archivos de audio (MP3, WAV, M4A) a texto y analizarlos usando modelos de lenguaje.

## 🚀 Características

- **Transcripción de Audio**: Convierte archivos de audio a texto usando OpenAI Whisper
- **Análisis con LangChain**: Analiza las transcripciones usando LangChain 1.* y GPT-3.5-turbo
- **Interfaz Intuitiva**: UI moderna y fácil de usar con Streamlit
- **Soporte Multi-formato**: Compatible con MP3, WAV y M4A

## 📋 Requisitos Previos

- Python 3.8 o superior
- Una API Key de OpenAI ([obtener aquí](https://platform.openai.com/api-keys))

## 🔧 Instalación

1. **Clonar o navegar al directorio del proyecto**

2. **Crear un entorno virtual** (recomendado):
```bash
python -m venv venv
```

3. **Activar el entorno virtual**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar las dependencias**:
```bash
pip install -r requirements.txt
```

## 🎯 Uso

1. **Ejecutar la aplicación**:
```bash
streamlit run app.py
```

2. **Configurar API Key**:
   - Ingresa tu OpenAI API Key en la barra lateral

3. **Cargar y Transcribir**:
   - Sube un archivo de audio (MP3, WAV o M4A)
   - Haz clic en "🎯 Transcribir Audio" para solo transcribir
   - O haz clic en "🤖 Transcribir y Analizar" para transcribir y obtener un análisis detallado

## 📦 Dependencias Principales

- `streamlit` - Framework para la interfaz web
- `langchain` - Framework para aplicaciones con LLMs
- `langchain-openai` - Integración de OpenAI con LangChain
- `openai` - Cliente oficial de OpenAI para Whisper
- `python-dotenv` - Manejo de variables de entorno

## 🔒 Seguridad

- **Nunca compartas tu API Key de OpenAI**
- La API Key se ingresa de forma segura en la interfaz (no se guarda en archivos)
- Para uso en producción, considera usar variables de entorno

## 📝 Estructura del Proyecto

```
audio analyzer-ai/
├── app.py              # Aplicación principal de Streamlit
├── requirements.txt    # Dependencias del proyecto
├── README.md          # Este archivo
└── venv/              # Entorno virtual (no incluido en git)
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request para sugerencias o mejoras.

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.
