
"""Burak AI Asistan - Dark Premium 2.2"""

import uuid
import streamlit as st

from yzo205_chat.model import ChatModel


# ==================================================
# SAYFA AYARLARI
# ==================================================

st.set_page_config(
    page_title="Burak AI Asistan",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==================================================
# TASARIM
# ==================================================

st.html("""
<style>

html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
footer, header {
    background-color: #101827 !important;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #0B1220 !important;
    border-right: 1px solid #263449;
}

[data-testid="stSidebar"] * {
    color: #D5DEEA;
}

/* LOGO */

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 0 25px;
}

.brand-icon {
    background: linear-gradient(135deg, #2563EB, #60A5FA);
    border-radius: 14px;
    padding: 10px;
    font-size: 25px;
}

.brand-title {
    font-size: 21px;
    font-weight: 700;
    color: white;
}

.brand-subtitle {
    color: #94A3B8;
    font-size: 12px;
}

/* SIDEBAR */

.section-label {
    color: #718096;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 25px;
    margin-bottom: 12px;
}

[data-testid="stSidebar"] div.stButton > button {
    background-color: #172337;
    color: #D5DEEA;
    border: 1px solid #293950;
    border-radius: 10px;
    text-align: left;
    transition: 0.2s;
}

[data-testid="stSidebar"] div.stButton > button:hover {
    background-color: #203B64;
    border-color: #3B82F6;
    color: white;
}

/* MODEL KARTI */

.model-card {
    background: #172337;
    border: 1px solid #293950;
    border-radius: 12px;
    padding: 13px;
    margin-top: 20px;
}

.model-name {
    color: #60A5FA;
    font-weight: 650;
    font-size: 13px;
}

.model-description {
    color: #94A3B8;
    font-size: 11px;
    margin-top: 5px;
    line-height: 1.8;
}

/* SOHBET BAŞLIĞI */

.main-header {
    background: #172337;
    border: 1px solid #293950;
    border-radius: 15px;
    padding: 22px 20px;
    margin-top: 20px;
    margin-bottom: 30px;
}+

.main-header-title {
    font-size: 19px;
    font-weight: 650;
    color: #F1F5F9;
}

.online {
    color: #4ADE80;
    font-size: 13px;
}

/* KARŞILAMA */

.welcome {
    text-align: center;
    padding: 65px 10px 45px;
}

.welcome-icon {
    font-size: 58px;
    margin-bottom: 15px;
}

.welcome h1 {
    color: #F8FAFC;
    font-size: 34px;
    font-weight: 750;
    margin-bottom: 10px;
}

.welcome p {
    color: #94A3B8;
    font-size: 15px;
    line-height: 1.8;
}

/* MESAJLAR */

[data-testid="stChatMessage"] {
    background: #1A293D;
    border: 1px solid #293950;
    border-radius: 15px;
    padding: 16px;
    margin-bottom: 15px;
}

[data-testid="stChatMessage"] p {
    color: #E2E8F0;
    line-height: 1.7;
}

/* MESAJ GİRİŞİ */

[data-testid="stChatInput"] {
    background: #101827 !important;
}

[data-testid="stChatInput"] > div {
    background: #172337 !important;
    border: 1px solid #35445B !important;
    border-radius: 15px !important;
}

[data-testid="stChatInput"] textarea {
    color: #F1F5F9 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
}

/* ALT BİLGİ */

.footer {
    text-align: center;
    color: #64748B;
    font-size: 11px;
    padding: 20px 0;
}

/* MOBİL */

@media (max-width: 768px) {
    .welcome {
        padding-top: 30px;
    }

    .welcome h1 {
        font-size: 25px;
    }
}

</style>
""")


# ==================================================
# OTURUM SİSTEMİ
# ==================================================

if "chat_sessions" not in st.session_state:

    first_id = str(uuid.uuid4())

    st.session_state.chat_sessions = {
        first_id: {
            "title": "Yeni sohbet",
            "messages": []
        }
    }

    st.session_state.active_chat_id = first_id


if "active_chat_id" not in st.session_state:

    st.session_state.active_chat_id = next(
        iter(st.session_state.chat_sessions)
    )


if "chat_model" not in st.session_state:
    st.session_state.chat_model = None


sessions = st.session_state.chat_sessions

active_chat = sessions[st.session_state.active_chat_id]

messages = active_chat["messages"]


# ==================================================
# SOL MENÜ
# ==================================================

with st.sidebar:

    st.html("""
    <div class="brand">
        <div class="brand-icon">🤖</div>
        <div>
            <div class="brand-title">Burak AI</div>
            <div class="brand-subtitle">
                Akıllı sohbet asistanı
            </div>
        </div>
    </div>
    """)

    # YENİ SOHBET

    if st.button(
        "＋ Yeni Sohbet",
        key="new_chat_button",
        use_container_width=True
    ):

        new_id = str(uuid.uuid4())

        sessions[new_id] = {
            "title": "Yeni sohbet",
            "messages": []
        }

        st.session_state.active_chat_id = new_id

        st.rerun()

    st.html("""
    <div class="section-label">
        SOHBET GEÇMİŞİ
    </div>
    """)

    # SOHBET GEÇMİŞİ LİSTESİ

    for chat_id, chat in reversed(list(sessions.items())):

        title = chat["title"]

        if chat_id == st.session_state.active_chat_id:
            label = f"🔵 {title}"
        else:
            label = f"💬 {title}"

        if st.button(
            label,
            key=f"history_{chat_id}",
            use_container_width=True
        ):

            st.session_state.active_chat_id = chat_id
            st.rerun()

    # MODEL BİLGİSİ

    st.html("""
    <div class="model-card">
        <div class="model-name">
            ● Qwen 2.5 · 3B
        </div>

        <div class="model-description">
            Yapay zekâ modeli<br>
            CPU tabanlı çalışma<br>
            GGUF Q4_K_M
        </div>
    </div>
    """)

    st.markdown("---")

    st.caption("Burak AI Asistan · Sürüm 2.2")


# ==================================================
# ANA EKRAN
# ==================================================

st.html("""
<div class="main-header">
    <div class="main-header-title">
        💬 Sohbet
    </div>

    <div class="online">
        ● Çevrimiçi
    </div>
</div>
""")


# ==================================================
# KARŞILAMA EKRANI
# ==================================================

if not messages:

    st.html("""
    <div class="welcome">

        <div class="welcome-icon">
            🤖
        </div>

        <h1>
            Burak AI Asistan
        </h1>

        <p>
            Akıllı sohbet deneyimine hoş geldin.<br>
            Bugün sana nasıl yardımcı olabilirim?
        </p>

    </div>
    """)


# ==================================================
# SOHBET MESAJLARI
# ==================================================

for message in messages:

    avatar = (
        "👤"
        if message["role"] == "user"
        else "🤖"
    )

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):

        st.markdown(message["content"])


# ==================================================
# YENİ MESAJ GÖNDERME
# ==================================================

if prompt := st.chat_input("Bir mesaj yaz..."):

    # KULLANICI MESAJI

    messages.append({
        "role": "user",
        "content": prompt
    })

    # SOHBET BAŞLIĞI

    if len(messages) == 1:

        active_chat["title"] = (
            prompt[:28] + "..."
            if len(prompt) > 28
            else prompt
        )

    with st.chat_message(
        "user",
        avatar="👤"
    ):

        st.markdown(prompt)

    # ASİSTAN YANITI

    with st.chat_message(
        "assistant",
        avatar="🤖"
    ):

        try:

            # MODELİ YÜKLE

            if st.session_state.chat_model is None:

                with st.spinner("Qwen modeli yükleniyor..."):

                    st.session_state.chat_model = ChatModel()

            # YANIT ÜRET

            with st.spinner("Yanıt hazırlanıyor..."):

                answer = st.session_state.chat_model.generate(
                    prompt,
                    history=messages[:-1]
                )

            st.markdown(answer)

            # YANITI KAYDET

            messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as exc:

            st.error(
                f"Sohbet sırasında hata oluştu: {exc}"
            )

            st.info(
                "Model yüklemesini, internet bağlantısını "
                "ve RAM durumunu kontrol edin."
            )

    st.rerun()


# ==================================================
# ALT BİLGİ
# ==================================================

st.html("""
<div class="footer">
    Burak AI tarafından oluşturulan yanıtlar hatalı olabilir.
</div>
""")
