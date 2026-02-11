
import io
import os
import tempfile
import streamlit as st
from src.domain.models import DashboardData
from src.infrastructure.llm_client import LLMClient
from src.ui.components.widgets import Widgets

def render_chat(data: DashboardData, llm_client: LLMClient):
    """Renders the AI assistant page."""
    Widgets.header("💬 Assistant IA", "Interrogez vos données en langage naturel")

    # Initialize State
    if "hist" not in st.session_state:
        st.session_state.hist = []
    if "pending_prompt" not in st.session_state:
        st.session_state.pending_prompt = ""
    if "chat_box_key" not in st.session_state:
        st.session_state.chat_box_key = 0

    # Quick Questions
    with st.expander("💡 Questions rapides", expanded=False):
        c1, c2, c3, c4 = st.columns(4)
        if c1.button("📊 Analyse DSO", use_container_width=True):
            st.session_state.pending_prompt = "Analyse le DSO et donne des recommandations actionnables."
            st.session_state.chat_box_key += 1
            st.rerun()
        if c2.button("👥 Top Clients", use_container_width=True):
            st.session_state.pending_prompt = "Quels sont les top clients et leur poids dans le CA ?"
            st.session_state.chat_box_key += 1
            st.rerun()
        if c3.button("⚠️ Risques", use_container_width=True):
            st.session_state.pending_prompt = "Quels sont les principaux risques financiers et où agir en priorité ?"
            st.session_state.chat_box_key += 1
            st.rerun()
        if c4.button("🎯 Actions", use_container_width=True):
            st.session_state.pending_prompt = "Donne 5 actions prioritaires cette semaine pour réduire le DSO."
            st.session_state.chat_box_key += 1
            st.rerun()

    # Voice Input (Simplified for modularity)
    with st.expander("🎙️ Vocal (optionnel)", expanded=True):
        try:
            from streamlit_mic_recorder import mic_recorder
            
            # Additional UI for voice
            col_lang, col_trans = st.columns(2)
            with col_lang:
                audio_lang = st.selectbox("Langue", ["ar", "fr", "en"], index=0, key="v_lang")
            with col_trans:
                translate_to_fr = st.toggle("Traduire", value=True, key="v_trans")

            audio = mic_recorder(start_prompt="🎤 CLIQUEZ POUR PARLER", stop_prompt="⏹️ ARRÊTER", key="v_mic_button")

            if audio:
                st.audio(audio['bytes'])
                with st.spinner("🎧 Transcription en cours..."):
                   # Note: We need a Transcription Service for this. kept simple here.
                   # For full feature parity we would need to import faster_whisper etc here or in a service.
                   # Just adding placeholder for now as it requires heavy dependencies.
                   st.warning("Transcription requires server-side Whisper setup.")
                   spoken_text = "" 
                
                if spoken_text:
                     st.session_state.pending_prompt = spoken_text
                     st.session_state.chat_box_key += 1
                     st.rerun()

        except ImportError:
            st.info("Module 'streamlit-mic-recorder' non détecté. Fonctionnalité vocale désactivée.")

    # Chat Display
    Widgets.section_title("💬 Conversation")
    st.markdown('<div class="chat-pro"><div class="chat-scroll">', unsafe_allow_html=True)
    
    if st.session_state.hist:
        for m in st.session_state.hist:
            if m["role"] == "user":
                st.markdown(f'<div class="msg-bubble-user"><strong>👤 Vous</strong>\n\n{m["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="msg-bubble-ai"><strong>🤖 Assistant</strong>\n\n{m["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(
            """<div style="text-align:center; padding:2.2rem 1rem; color:#94a3b8;">
              <div style="font-size:3.2rem; margin-bottom:0.6rem;">💬</div>
              <div style="font-size:1.15rem; font-weight:800; color:#64748b;">Posez votre première question</div>
            </div>""",
            unsafe_allow_html=True,
        )
    st.markdown('</div></div>', unsafe_allow_html=True)

    # Input Form
    with st.form(key=f"chat_form_{st.session_state.chat_box_key}", clear_on_submit=True):
        col_inp, col_send = st.columns([6, 1.2])
        default_text = st.session_state.pending_prompt or ""
        with col_inp:
            user_msg = st.text_area(label="Question", value=default_text, placeholder="Posez une question...", height=100, label_visibility="collapsed")
        with col_send:
            send = st.form_submit_button("📤 Envoyer", use_container_width=True)

    st.session_state.pending_prompt = ""

    if send and user_msg and user_msg.strip():
        user_msg = user_msg.strip()
        st.session_state.hist.append({"role": "user", "content": user_msg})
        
        with st.spinner("🤔 Analyse..."):
            ans = llm_client.ask_assistant(user_msg, data)
        
        st.session_state.hist.append({"role": "assistant", "content": ans})
        st.session_state.chat_box_key += 1
        st.rerun()

    # Utilities
    colx1, colx2 = st.columns([1, 1])
    with colx1:
        if st.button("🗑️ Effacer conversation", use_container_width=True):
            st.session_state.hist = []
            st.session_state.chat_box_key += 1
            st.rerun()
    with colx2:
        st.download_button(
            label="⬇️ Export chat (.txt)",
            data="\n\n".join([f'{m["role"].upper()}: {m["content"]}' for m in st.session_state.hist]),
            file_name="chat_paramedics.txt",
            mime="text/plain",
            use_container_width=True,
        )
