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

# Adicione novos painéis aqui. O arquivo deve ficar na mesma pasta do app.py.
HTML_PANELS = [
    {"file": "scorecard.html", "label": "Scorecard", "icon": "▦", "height": 2800},
    {"file": "radar_heineken_ultimate.html", "label": "Radar Heineken Ultimate", "icon": "◉", "height": 3400},
    {"file": "Overview Share NAB.html", "label": "Overview Share NAB", "icon": "◫", "height": 3800},
    # {"file": "novo_painel.html", "label": "Novo painel", "icon": "▤", "height": 3000},
]

st.markdown(
    """
    <style>
      :root {
        --ambev-blue: #001E50;
        --ambev-blue-2: #003B71;
        --ambev-cyan: #00A7E1;
        --ambev-sky: #EAF7FC;
        --ambev-ink: #12263A;
        --ambev-muted: #60758A;
        --ambev-line: #DCE6EE;
        --ambev-bg: #F4F7FA;
      }
      html, body, [class*="css"] { font-family: "Segoe UI", Arial, sans-serif; }
      .stApp { background: var(--ambev-bg); color: var(--ambev-ink); }
      [data-testid="stHeader"] { background: transparent; }
      [data-testid="stToolbar"] { z-index: 20; }
      #MainMenu { visibility: hidden; }
      footer { visibility: hidden; }
      .block-container { max-width: 1740px; padding: 1.15rem 2rem 2.5rem; }

      /* Login */
      .auth-spacer { height: 8vh; }
      .auth-card {
        max-width: 500px; margin: 0 auto; padding: 2.35rem 2.55rem 2rem;
        background: #fff; border: 1px solid var(--ambev-line); border-radius: 20px;
        box-shadow: 0 22px 65px rgba(0,30,80,.12); text-align: center;
        position: relative; overflow: hidden;
      }
      .auth-card::before {
        content: ""; position: absolute; inset: 0 0 auto; height: 7px;
        background: linear-gradient(90deg,var(--ambev-blue),var(--ambev-cyan));
      }
      .brand-symbol {
        width: 68px; height: 68px; margin: 0 auto 1.25rem; display: grid;
        place-items: center; border-radius: 18px; color: #fff; font-size: 30px;
        font-weight: 800; background: linear-gradient(145deg,var(--ambev-blue),var(--ambev-blue-2));
        box-shadow: 0 10px 24px rgba(0,59,113,.22);
      }
      .auth-eyebrow { color: var(--ambev-cyan); font-size: .75rem; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; }
      .auth-card h1 { margin: .45rem 0 .4rem; color: var(--ambev-blue); font-size: 1.85rem; letter-spacing: -.025em; }
      .auth-copy { color: var(--ambev-muted); line-height: 1.55; margin: 0 auto 1.5rem; max-width: 390px; }
      .auth-button {
        display: flex; align-items: center; justify-content: center; gap: 12px;
        width: 100%; padding: 14px 18px; box-sizing: border-box; border-radius: 10px;
        background: var(--ambev-blue); color: #fff !important; text-decoration: none;
        font-weight: 750; transition: transform .15s ease, box-shadow .15s ease, background .15s ease;
      }
      .auth-button:hover { background: var(--ambev-blue-2); transform: translateY(-1px); box-shadow: 0 10px 22px rgba(0,30,80,.18); }
      .microsoft-mark { display:grid; grid-template-columns:9px 9px; grid-template-rows:9px 9px; gap:2px; }
      .microsoft-mark span:nth-child(1){background:#f25022}.microsoft-mark span:nth-child(2){background:#7fba00}
      .microsoft-mark span:nth-child(3){background:#00a4ef}.microsoft-mark span:nth-child(4){background:#ffb900}
      .auth-security { color:#7A8DA0; font-size:.78rem; margin:1rem 0 0; }

      /* Cabeçalho */
      .app-masthead {
        min-height: 82px; display:flex; align-items:center; justify-content:space-between;
        gap: 20px; padding: 1.15rem 1.35rem; border-radius: 18px;
        color:#fff; background: linear-gradient(112deg,var(--ambev-blue) 0%,var(--ambev-blue-2) 72%,#006A9D 100%);
        box-shadow: 0 12px 30px rgba(0,30,80,.18); position:relative; overflow:hidden;
      }
      .app-masthead::after {
        content:""; position:absolute; width:240px; height:240px; right:-70px; top:-105px;
        border:38px solid rgba(255,255,255,.07); border-radius:50%;
      }
      .brand-group { display:flex; align-items:center; gap:14px; position:relative; z-index:1; }
      .app-mark {
        width:48px; height:48px; flex:0 0 48px; display:grid; place-items:center;
        border-radius:13px; background:#fff; color:var(--ambev-blue); font-weight:900; font-size:22px;
      }
      .app-masthead h1 { margin:0; color:#fff; font-size:1.45rem; letter-spacing:-.02em; }
      .app-masthead p { margin:.2rem 0 0; color:#D9EDF7; font-size:.88rem; }
      .geo-pill { position:relative; z-index:1; padding:.45rem .75rem; border:1px solid rgba(255,255,255,.3); border-radius:999px; font-size:.75rem; font-weight:750; letter-spacing:.06em; }

      .session-row { margin:.55rem 0 .35rem; }
      .user-chip { color:var(--ambev-muted); font-size:.8rem; text-align:right; padding-top:.45rem; }
      .user-chip strong { color:var(--ambev-blue); }
      div[data-testid="stButton"] button { border-radius:9px; border-color:#CCD9E4; font-weight:650; }
      div[data-testid="stButton"] button:hover { border-color:var(--ambev-cyan); color:var(--ambev-blue); }

      /* Abas */
      div[data-testid="stTabs"] { background:#fff; border:1px solid var(--ambev-line); border-radius:16px; padding:.4rem .65rem .75rem; box-shadow:0 8px 22px rgba(0,30,80,.06); }
      div[data-testid="stTabs"] [data-baseweb="tab-list"] { gap:8px; border-bottom:1px solid var(--ambev-line); padding:.25rem .25rem 0; }
      div[data-testid="stTabs"] button { color:#526A80; font-weight:700; border-radius:9px 9px 0 0; padding:.75rem 1rem; }
      div[data-testid="stTabs"] button:hover { color:var(--ambev-blue); background:var(--ambev-sky); }
      div[data-testid="stTabs"] button[aria-selected="true"] { color:var(--ambev-blue); background:#F3FAFD; }
      div[data-testid="stTabs"] [data-baseweb="tab-highlight"] { background:var(--ambev-cyan); height:3px; border-radius:3px 3px 0 0; }
      div[data-testid="stIFrame"] { margin-top:.45rem; border-radius:12px; overflow:hidden; background:#fff; }
      iframe { border:0 !important; background:#fff; }

      .missing-files { padding:.85rem 1rem; border-radius:10px; background:#FFF8E6; border:1px solid #F4D691; color:#755500; font-size:.86rem; }
      @media(max-width:700px){
        .block-container{padding:.75rem .55rem 1.5rem}.auth-card{padding:2rem 1.25rem 1.5rem}
        .app-masthead{padding:1rem;min-height:70px}.geo-pill{display:none}.app-mark{width:42px;height:42px;flex-basis:42px}
        .app-masthead h1{font-size:1.15rem}.app-masthead p{font-size:.77rem}
        .user-chip{text-align:left}.session-row{margin-bottom:.55rem}
        div[data-testid="stTabs"]{padding:.25rem}.block-container iframe{min-width:100%}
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
    _, center, _ = st.columns([1, 1.38, 1])
    with center:
        st.markdown(
            f"""
            <div class="auth-card">
              <div class="brand-symbol">A</div>
              <div class="auth-eyebrow">Ecossistema Gestão OFF CO</div>
              <h1>Ambev Scorecard</h1>
              <p class="auth-copy">Indicadores comerciais, performance e inteligência de mercado em um único ambiente.</p>
              <a class="auth-button" href="{microsoft_login_url()}">
                <span class="microsoft-mark" aria-hidden="true"><span></span><span></span><span></span><span></span></span>
                <span>Entrar com Microsoft</span>
              </a>
              <p class="auth-security">Acesso seguro com sua conta corporativa</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def resolve_panels() -> tuple[list[dict], list[str]]:
    panels, missing = [], []
    for item in HTML_PANELS:
        path = BASE_DIR / item["file"]
        if path.is_file():
            panels.append({**item, "path": path})
        else:
            missing.append(item["file"])
    return panels, missing


def render_panel(panel: dict) -> None:
    try:
        content = panel["path"].read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        content = panel["path"].read_text(encoding="latin-1")
    except OSError as exc:
        st.error(f"Não foi possível abrir {panel['file']}: {exc}")
        return
    components.html(content, height=int(panel.get("height", 3000)), scrolling=True)


# Mantém o fluxo de autenticação usado no aplicativo atual.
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
    <div class="app-masthead">
      <div class="brand-group">
        <div class="app-mark">A</div>
        <div><h1>Ambev Scorecard</h1><p>Performance comercial e inteligência de mercado</p></div>
      </div>
      <div class="geo-pill">GESTÃO OFF CO</div>
    </div>
    """,
    unsafe_allow_html=True,
)

user_col, logout_col = st.columns([6, 1])
with user_col:
    st.markdown(
        f'<div class="user-chip">Conectado como <strong>{html.escape(str(user_name))}</strong></div>',
        unsafe_allow_html=True,
    )
with logout_col:
    if st.button("Sair", use_container_width=True):
        st.session_state.clear()
        st.query_params.clear()
        st.rerun()

panels, missing = resolve_panels()
if not panels:
    st.error("Nenhum HTML configurado foi encontrado na mesma pasta do app.py.")
    st.stop()
if missing:
    st.markdown(
        '<div class="missing-files"><strong>Aviso:</strong> estes painéis serão exibidos quando os arquivos forem adicionados: '
        + html.escape(", ".join(missing)) + "</div>",
        unsafe_allow_html=True,
    )

tabs = st.tabs([f"{panel['icon']}  {panel['label']}" for panel in panels])
for tab, panel in zip(tabs, panels):
    with tab:
        render_panel(panel)
