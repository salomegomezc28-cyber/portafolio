import streamlit as st

# ─────────────────────────────────────────────
# CONFIGURACIÓN
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Portafolio - Salome Gomez",
    page_icon="💖",
    layout="wide"
)

# ─────────────────────────────────────────────
# ESTILOS CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');

:root {
    --pink-main: #ff4fa3;
    --pink-soft: #ff85c2;
    --pink-light: #ffc2e2;
    --dark-bg: #0f0f14;
    --dark-card: rgba(255,255,255,0.05);
    --dark-border: rgba(255,255,255,0.08);
    --text-main: #f5f5f7;
    --text-muted: #c8bfd3;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    scroll-behavior: smooth;
}

/* Fondo principal */
.stApp {
    background:
        radial-gradient(circle at top left, rgba(255,79,163,0.22), transparent 28%),
        radial-gradient(circle at bottom right, rgba(255,133,194,0.18), transparent 32%),
        linear-gradient(135deg, #0f0f14 0%, #1a1020 50%, #25112d 100%);
    color: var(--text-main);
}

/* Contenedor principal */
.block-container {
    max-width: 1300px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* Sidebar oculta */
section[data-testid="stSidebar"] {
    display: none;
}

/* Tipografía */
h1, h2, h3 {
    font-family: 'Poppins', sans-serif;
    letter-spacing: -0.04em;
    color: white;
}

p, span {
    color: var(--text-muted);
}

/* Línea */
hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(255,79,163,0.45),
        transparent
    ) !important;
    margin: 2rem 0 !important;
}

/* HEADER */
.hero-card {
    position: relative;
    overflow: hidden;
    background:
        linear-gradient(
            135deg,
            rgba(255,79,163,0.16),
            rgba(255,133,194,0.08)
        ),
        rgba(255,255,255,0.04);

    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 32px;
    padding: 65px 55px;
    margin-bottom: 40px;

    backdrop-filter: blur(14px);

    box-shadow:
        0 25px 70px rgba(0,0,0,0.35),
        inset 0 1px 0 rgba(255,255,255,0.06);
}

.hero-card::before {
    content: "";
    position: absolute;
    inset: -2px;

    background:
        radial-gradient(circle at 90% 12%, rgba(255,79,163,0.30), transparent 28%),
        radial-gradient(circle at 10% 90%, rgba(255,133,194,0.20), transparent 30%);

    pointer-events: none;
}

.hero-card > * {
    position: relative;
    z-index: 2;
}

.hero-card h1 {
    margin: 0;
    font-size: clamp(2.5rem, 6vw, 5rem);
    font-weight: 800;

    background: linear-gradient(
        90deg,
        #ffffff,
        #ff85c2,
        #ff4fa3
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    margin-top: 20px;
    max-width: 780px;
    line-height: 1.8;
    font-size: 1.08rem;
    color: #f2d8e8;
}

.hero-pill {
    display: inline-flex;
    align-items: center;
    gap: 10px;

    margin-top: 24px;

    padding: 12px 22px;

    border-radius: 999px;

    background: linear-gradient(
        135deg,
        #ff4fa3,
        #ff85c2
    );

    color: white;
    font-weight: 700;
    font-size: 0.85rem;

    box-shadow: 0 12px 30px rgba(255,79,163,0.28);
}

/* TITULO SECCIÓN */
.section-title {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 18px;
    gap: 20px;
}

.section-title h3 {
    margin: 0;
    font-size: 1.6rem;
    font-weight: 800;
}

.section-pill {
    background: rgba(255,79,163,0.12);
    border: 1px solid rgba(255,79,163,0.28);

    color: #ffb5da;

    padding: 10px 16px;
    border-radius: 999px;

    font-size: 0.82rem;
    font-weight: 700;
}

/* APP CARD */
.app-card {
    position: relative;

    min-height: 285px;

    background:
        linear-gradient(
            180deg,
            rgba(255,255,255,0.06),
            rgba(255,255,255,0.03)
        ),
        rgba(255,255,255,0.03);

    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 28px;

    padding: 28px;

    margin-bottom: 20px;

    backdrop-filter: blur(14px);

    transition:
        transform 0.28s ease,
        box-shadow 0.28s ease,
        border-color 0.28s ease;

    box-shadow:
        0 18px 42px rgba(0,0,0,0.24),
        inset 0 1px 0 rgba(255,255,255,0.05);
}

.app-card:hover {
    transform: translateY(-8px);

    border-color: rgba(255,79,163,0.55);

    box-shadow:
        0 28px 60px rgba(255,79,163,0.20),
        0 0 0 1px rgba(255,79,163,0.10);
}

.app-card h3 {
    font-size: 1.22rem;
    margin-bottom: 12px;
    color: white !important;
    font-weight: 700;
}

.app-card p {
    font-size: 0.94rem;
    line-height: 1.7;
    color: var(--text-muted) !important;
}

/* Tags */
.tag {
    display: inline-block;

    background: rgba(255,79,163,0.12);
    border: 1px solid rgba(255,79,163,0.25);

    color: #ffb5da;

    border-radius: 999px;

    padding: 5px 12px;

    font-size: 0.72rem;
    font-weight: 700;

    margin-right: 6px;
    margin-bottom: 14px;
}

/* Botón */
.app-link {
    display: inline-flex;
    align-items: center;
    justify-content: center;

    background: linear-gradient(
        135deg,
        #ff4fa3,
        #ff85c2
    );

    color: white !important;

    padding: 12px 20px;

    border-radius: 14px;

    text-decoration: none;

    font-weight: 700;
    font-size: 0.88rem;

    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease,
        filter 0.25s ease;

    box-shadow:
        0 12px 30px rgba(255,79,163,0.26);
}

.app-link:hover {
    transform: translateY(-3px);

    filter: brightness(1.05);

    box-shadow:
        0 18px 38px rgba(255,79,163,0.34);
}

/* Contacto */
.contact-card {
    text-align: center;

    background:
        linear-gradient(
            135deg,
            rgba(255,79,163,0.14),
            rgba(255,133,194,0.08)
        ),
        rgba(255,255,255,0.04);

    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 30px;

    padding: 45px;

    margin-top: 25px;

    backdrop-filter: blur(12px);

    box-shadow:
        0 22px 60px rgba(0,0,0,0.28);
}

.contact-card h3 {
    font-size: 1.7rem;
    margin-bottom: 12px;
}

.contact-item {
    display: inline-flex;
    align-items: center;
    gap: 10px;

    margin-top: 16px;

    padding: 14px 24px;

    background: rgba(255,79,163,0.10);

    border: 1px solid rgba(255,79,163,0.22);

    border-radius: 999px;

    text-decoration: none;

    color: white !important;

    font-weight: 600;

    transition: 0.25s ease;
}

.contact-item:hover {
    background: rgba(255,79,163,0.18);

    transform: translateY(-2px);

    border-color: rgba(255,79,163,0.50);
}

/* Footer */
.footer-text {
    text-align: center;
    color: rgba(255,255,255,0.45);
    font-size: 0.82rem;
}

/* Responsive */
@media (max-width: 900px) {

    .hero-card {
        padding: 38px 26px;
    }

    .app-card {
        min-height: auto;
    }

    .section-title {
        flex-direction: column;
        align-items: flex-start;
    }
}

</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-card">

<h1>💖 Portafolio de Apps IA</h1>

<p class="hero-subtitle">
Colección de aplicaciones interactivas desarrolladas con Streamlit,
Inteligencia Artificial, NLP, OCR y herramientas multimodales.
</p>

<p class="hero-pill">
✨ Streamlit · IA · NLP · OCR · IoT
</p>

</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# APPS
# ─────────────────────────────────────────────
apps = [

    {
        "emoji": "🖥️",
        "nombre": "Primer App",
        "desc": "Introducción interactiva a Streamlit con componentes dinámicos y UI responsive.",
        "tags": ["Streamlit", "UI"],
        "link": "https://introappsalome.streamlit.app/"
    },

    {
        "emoji": "🎤",
        "nombre": "Traductor de Voz",
        "desc": "Traducción de voz a texto en tiempo real con generación de audio multilenguaje.",
        "tags": ["Voz", "Audio", "Traducción"],
        "link": "https://traductor-8xrrgcnxzowkxpxuudczzf.streamlit.app/"
    },

    {
        "emoji": "🔊",
        "nombre": "Texto a Audio",
        "desc": "Conversión inteligente de texto escrito en audio descargable.",
        "tags": ["Audio", "gTTS"],
        "link": "https://fabula.streamlit.app/"
    },

    {
        "emoji": "😊",
        "nombre": "Sentimientos",
        "desc": "Análisis emocional de textos usando procesamiento de lenguaje natural.",
        "tags": ["NLP", "TextBlob"],
        "link": "https://sentimenta-l42ndexsmdihh7bucnlkai.streamlit.app/"
    },

    {
        "emoji": "📝",
        "nombre": "Analizador de Texto",
        "desc": "Procesamiento avanzado de texto y frecuencia léxica.",
        "tags": ["Texto", "NLP"],
        "link": "#"
    },

    {
        "emoji": "☁️",
        "nombre": "WordCloud",
        "desc": "Generador de nubes de palabras dinámicas y personalizadas.",
        "tags": ["WordCloud", "Visualización"],
        "link": "https://wordcloud-lq7zgns9cduvey7app8zhjz.streamlit.app/"
    },

    {
        "emoji": "🔍",
        "nombre": "TF-IDF",
        "desc": "Motor de búsqueda semántica usando TF-IDF y similitud coseno.",
        "tags": ["TF-IDF", "NLP"],
        "link": "https://knpbfulgxje75zojzfcaca.streamlit.app/"
    },

    {
        "emoji": "📷",
        "nombre": "OCR",
        "desc": "Reconocimiento óptico de caracteres mediante visión computacional.",
        "tags": ["OCR", "OpenCV"],
        "link": "https://aiwzjj9fzjyexrpts7et5n.streamlit.app/"
    },

    {
        "emoji": "📷🔊",
        "nombre": "OCR Audio",
        "desc": "Extracción de texto desde imágenes con traducción y síntesis de voz.",
        "tags": ["OCR", "Audio"],
        "link": "https://ocr-audio-ehgpaftg26en4t7rgtlvm2.streamlit.app/"
    },

    {
        "emoji": "💬",
        "nombre": "Chat PDF",
        "desc": "Chatbot inteligente para consultar documentos PDF usando RAG.",
        "tags": ["PDF", "Chatbot", "IA"],
        "link": "https://chatpdf-bcrnewriuw79vmnp6zjfst.streamlit.app/"
    },
]

# ─────────────────────────────────────────────
# TÍTULO SECCIÓN
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="section-title">

<h3>🚀 {len(apps)} aplicaciones disponibles</h3>

<span class="section-pill">
Modern UI · IA · Streamlit
</span>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ─────────────────────────────────────────────
# GRID CARDS
# ─────────────────────────────────────────────
cols = st.columns(3)

for i, app in enumerate(apps):

    with cols[i % 3]:

        tags_html = "".join(
            [f'<span class="tag">{t}</span>' for t in app["tags"]]
        )

        st.markdown(f"""
        <div class="app-card">

            <h3>{app['emoji']} {app['nombre']}</h3>

            {tags_html}

            <p>{app['desc']}</p>

            <a href="{app['link']}"
               target="_blank"
               class="app-link">

               ✨ Abrir aplicación

            </a>

        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# CONTACTO
# ─────────────────────────────────────────────
st.markdown("---")

st.markdown("""
<div class="contact-card">

<h3>📬 Contacto</h3>

<p>
¿Tienes preguntas, ideas o feedback sobre alguna aplicación?
</p>

<a href="mailto:sgomezc16@eafit.edu.co"
   class="contact-item">

   ✉️ sgomezc16@eafit.edu.co

</a>

<br><br>

<p style="
    color: rgba(255,255,255,0.45);
    font-size: 0.82rem;
    margin: 0;
">

🎓 Universidad EAFIT · Interfaces Multimodales

</p>

</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("---")

st.markdown("""
<p class="footer-text">

Desarrollado con 💖 usando Streamlit · 2026

</p>
""", unsafe_allow_html=True)
