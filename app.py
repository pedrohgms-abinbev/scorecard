from pathlib import Path
from urllib.parse import urlencode
import html

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Ambev Scorecard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CLIENT_ID = "301a8057-a1a3-4174-bfb9-5b4996dc7fd8"
TENANT_ID = "cef04b19-7776-4a94-b89b-375c77a8f936"
REDIRECT_URI = "https://ecossistemagestaooffco.streamlit.app/"
BASE_DIR = Path(__file__).resolve().parent

# Cada item existente nesta lista aparece como uma aba.
# Para adicionar outro HTML, copie o arquivo para a pasta do app.py e acrescente outro item.
HTML_PANELS = [
    {"file": "scorecard.html", "label": "Scorecard", "height": 2600},
    {
        "file": "radar_heineken_ultimate.html",
        "label": "Radar Heineken Ultimate",
        "height": 3000,
    },
    {
        "file": "Overview Share NAB.html",
        "label": "Overview Share NAB",
        "height": 3600,
    },
    # {"file": "novo_painel.html", "label": "Novo painel", "height": 2600},
]

st.markdown(
    """
    <style>
      .stApp { background: #f6f8f9; }
      [data-testid="stHeader"] { background: transparent; }
      .block-container { max-width: 1680px; padding: 1.35rem 2rem 2rem; }
      .auth-spacer { height: 7vh; }
      .auth-card {
        max-width: 510px; margin: 0 auto; padding: 2.25rem 2.6rem 2rem;
        border: 1px solid #e1e9e6; border-radius: 18px; background: #fff;
        box-shadow: 0 12px 38px rgba(20,50,45,.09); text-align: center;
      }
      .auth-logo, .app-mark {
        display: grid; place-items: center; color: #fff;
        background: linear-gradient(145deg,#08784f,#174c62);
      }
      .auth-logo { width: 58px; height: 58px; margin: 0 auto 1.1rem; border-radius: 15px; font-size: 28px; }
      .auth-rule { height: 1px; background: #e8eeeb; margin: 1.1rem 0; }
      .auth-card h1 { margin: 0; color: #173b36; font-size: 1.8rem; }
      .auth-subtitle { margin: .35rem 0 1rem; color: #08784f; font-weight: 700; }
      .auth-copy { margin: 0 0 1.25rem; color: #687b78; font-size: .94rem; }
      .auth-button {
        display: flex; align-items: center; justify-content: center; gap: 12px;
        padding: 13px 20px; border-radius: 9px; color: #fff !important;
        background: #08784f; text-decoration: none; font-weight: 700;
      }
      .microsoft-mark { display:grid; grid-template-columns:9px 9px; grid-template-rows:9px 9px; gap:2px; }
      .microsoft-mark span:nth-child(1){background:#f25022}.microsoft-mark span:nth-child(2){background:#7fba00}
      .microsoft-mark span:nth-child(3){background:#00a4ef}.microsoft-mark span:nth-child(4){background:#ffb900}
      .auth-security { color:#879793; font-size:.78rem; margin:1rem 0 0; }
      .app-masthead {
        display: flex; align-items: center; gap: 13px; padding: 1rem 1.2rem;
        border: 1px solid #e1e9e6; border-radius: 13px; background: #fff; margin-bottom: 1rem;
      }
      .app-mark { width: 43px; height: 43px; flex: 0 0 43px; border-radius: 11px; font-size: 22px; }
      .app-masthead h1 { margin: 0; color: #173b36; font-size: 1.35rem; }
      .app-masthead p { margin: .15rem 0 0; color: #71827e; font-size: .86rem; }
      .user-chip { color: #657873; font-size: .82rem; text-align: right; padding-top: .35rem; }
      div[data-testid="stTabs"] button { font-weight: 700; }
      div[data-testid="stTabs"] button[aria-selected="true"] { color: #08784f; }
      div[data-testid="stTabs"] [data-baseweb="tab-highlight"] { background: #08784f; }
      div[data-testid="stTabs"] [data-baseweb="tab-list"] { gap: 5px; }
      iframe { border: 0; }
      @media (max-width: 700px) {
        .block-container { padding: 1rem .65rem 1.5rem; }
        .auth-card { padding: 1.8rem 1.2rem; }
        .app-masthead { padding: .8rem; }
        .app-masthead h1 { font-size: 1.15rem; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


def microsoft_login_url() -> str:
    params = {
        "client_id": CLIENT_ID,
        "response_type": "code",
        "redirect_uri": REDIRECT_URI,
        "scope": "openid profile email User.Read",
    }
    return f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/authorize?{urlencode(params)}"


def show_login() -> None:
    st.markdown('<div class="auth-spacer"></div>', unsafe_allow_html=True)
    _, center, _ = st.columns([1, 1.45, 1])
    with center:
        st.markdown(
            f"""
            <div class="auth-card">
              <div class="auth-logo">📊</div><div class="auth-rule"></div>
              <h1>Ambev Scorecard</h1>
              <p class="auth-subtitle">Acompanhamento comercial</p>
              <p class="auth-copy">Entre com sua conta corporativa Microsoft para acessar os painéis.</p>
              <a class="auth-button" href="{microsoft_login_url()}">
                <span class="microsoft-mark"><span></span><span></span><span></span><span></span></span>
                <span>Entrar com Microsoft</span>
              </a>
              <p class="auth-security">Conexão segura com sua conta corporativa</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def resolve_panels() -> list[dict]:
    panels = []
    for item in HTML_PANELS:
        path = BASE_DIR / item["file"]
        if path.is_file():
            panels.append({**item, "path": path})
    return panels


def render_panel(panel: dict) -> None:
    try:
        content = panel["path"].read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        content = panel["path"].read_text(encoding="latin-1")
    except OSError as exc:
        st.error(f"Não foi possível abrir {panel['file']}: {exc}")
        return
    components.html(content, height=int(panel.get("height", 2600)), scrolling=True)


# Mantém o fluxo OAuth utilizado no código fornecido.
if "code" in st.query_params:
    st.session_state.autenticado = True

if not st.session_state.get("autenticado", False):
    show_login()
    st.stop()

user_name = "Usuário autenticado"
try:
    if st.user.is_logged_in:
        user_name = (
            getattr(st.user, "name", None)
            or getattr(st.user, "preferred_username", None)
            or getattr(st.user, "email", None)
            or user_name
        )
except Exception:
    pass

st.markdown(
    """
    <div class="app-masthead"><div class="app-mark">📊</div><div>
      <h1>Ambev Scorecard</h1><p>Painéis de performance e acompanhamento</p>
    </div></div>
    """,
    unsafe_allow_html=True,
)

user_col, logout_col = st.columns([6, 1])
with user_col:
    st.markdown(
        f'<div class="user-chip">Conectado: {html.escape(str(user_name))}</div>',
        unsafe_allow_html=True,
    )
with logout_col:
    if st.button("Sair", use_container_width=True):
        st.session_state.clear()
        st.query_params.clear()
        st.rerun()

panels = resolve_panels()
if not panels:
    st.error("Nenhum HTML configurado foi encontrado na mesma pasta do app.py.")
    st.stop()

missing = [item["file"] for item in HTML_PANELS if not (BASE_DIR / item["file"]).is_file()]
if missing:
    st.warning("Arquivos ainda não encontrados: " + ", ".join(missing))

tabs = st.tabs([panel["label"] for panel in panels])
for tab, panel in zip(tabs, panels):
    with tab:
        render_panel(panel)
