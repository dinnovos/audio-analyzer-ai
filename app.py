import streamlit as st
import os
import tempfile
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from openai import OpenAI

# Configure page settings
st.set_page_config(
    page_title="Analizador de Audio con IA",
    page_icon="🎙️",
    layout="centered"
)

def transcribe_audio_with_openai(api_key, audio_file_path):
    """Transcribe audio using OpenAI Whisper API"""
    client = OpenAI(api_key=api_key)
    with open(audio_file_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )
    return transcript.text

def analyze_with_langchain(api_key, transcription_text):
    """Analyze transcription using LangChain with OpenAI"""
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=api_key
    )
    
    prompt = f"""Analiza detalladamente la siguiente transcripción de audio y proporciona:

1. **Resumen breve**: Un resumen conciso del contenido principal

2. **Puntos clave**: Los temas o ideas más importantes mencionados

3. **Análisis de participantes**: 
   - Número estimado de personas que hablan
   - Roles o características de cada participante (si es identificable)

4. **Análisis de tono y estado emocional**:
   - Tono general de la conversación (formal, informal, profesional, casual, etc.)
   - Estados de ánimo detectados en los participantes
   - Indicadores emocionales como:
     * Estrés o tensión
     * Angustia o preocupación
     * Ansiedad o nerviosismo
     * Tranquilidad o calma
     * Entusiasmo o energía
     * Frustración o molestia
   - Cambios de tono a lo largo de la conversación

5. **Observaciones adicionales**: Cualquier patrón comunicativo relevante o contexto importante

Transcripción:
{transcription_text}
"""
    
    messages = [HumanMessage(content=prompt)]
    response = llm.invoke(messages)
    return response.content

def main():
    st.title("🎙️ Audio Analyzer AI")
    st.write("Sube un archivo MP3 para transcribirlo a texto usando OpenAI Whisper y analizarlo con LangChain.")

    # Sidebar for API Key
    with st.sidebar:
        st.header("⚙️ Configuración")
        api_key = st.text_input("OpenAI API Key", type="password")
        if not api_key:
            st.warning("Por favor ingresa tu API Key de OpenAI para continuar.")
            st.stop()
        
        st.divider()
        st.info("💡 Este proyecto usa:\n- OpenAI Whisper para transcripción\n- LangChain para análisis con LLM")

    # File uploader
    uploaded_file = st.file_uploader("Elige un archivo MP3", type=["mp3", "wav", "m4a"])

    if uploaded_file is not None:
        st.audio(uploaded_file, format=f"audio/{uploaded_file.name.split('.')[-1]}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            transcribe_btn = st.button("🎯 Transcribir Audio", use_container_width=True)
        
        with col2:
            analyze_btn = st.button("🤖 Transcribir y Analizar", use_container_width=True)
        
        if transcribe_btn or analyze_btn:
            with st.spinner("Transcribiendo audio..."):
                try:
                    # Create a temporary file to save the uploaded audio
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_file_path = tmp_file.name

                    # Transcribe
                    transcription = transcribe_audio_with_openai(api_key, tmp_file_path)
                    
                    # Display transcription
                    st.success("¡Transcripción completada!")
                    st.subheader("📝 Texto Transcrito")
                    st.text_area("", value=transcription, height=200, label_visibility="collapsed")
                    
                    # Analyze with LangChain if requested
                    if analyze_btn:
                        with st.spinner("Analizando con LangChain..."):
                            analysis = analyze_with_langchain(api_key, transcription)
                            st.subheader("🔍 Análisis con LangChain")
                            st.markdown(analysis)
                    
                    # Cleanup
                    os.remove(tmp_file_path)
                    
                except Exception as e:
                    st.error(f"Ocurrió un error: {str(e)}")

if __name__ == "__main__":
    main()
