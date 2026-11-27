"""Identidade visual do SafraTech: tema claro (verde-escuro, branco, dourado e cinza-claro), barra lateral, banner,
cartões da tela inicial e rodapé.

Só cuida da aparência: nenhuma função daqui consulta bancos ou altera a lógica dos módulos.
"""
from __future__ import annotations

import base64
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
BANNER = RAIZ / "assets" / "banner_campo.jpg"

# ---------------------------------------------------------------- paleta
VERDE = "#0F3A1D"          # cor principal (barra lateral, títulos, ícones)
VERDE_MEDIO = "#1E5631"
DOURADO = "#E0AE33"        # destaques, bordas e item ativo
CINZA_CLARO = "#F1F2EF"    # faixas e fundos secundários
CINZA_BORDA = "#E4E6E1"
CINZA_TEXTO = "#5B625B"    # textos secundários
TEXTO = "#1D261E"

# ---------------------------------------------------------------- ícones (SVG próprios, sem dependências externas)
_SVG_PLANTA = ('<path d="M31 58 C31 46 31 38 33 30" stroke="{c}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
               '<path d="M31 40 C18 41 6 33 4 17 C19 16 30 25 31 40 Z" fill="{c}"/>'
               '<path d="M33 31 C33 14 45 3 62 2 C62 20 50 31 33 31 Z" fill="{c}"/>')
_SVG_BOI = ('<path d="M12 20 C12 13 17 11 24 11 L62 11 C68 11 72 9 76 6 L82 4 C86 3 89 5 91 8 L97 18 C99 22 97 26 93 26 '
            'L87 26 C84 26 82 25 80 23 L76 26 C75 31 74 36 72 40 L24 41 C17 40 13 35 12 29 Z" fill="{c}"/>'
            '<rect x="16" y="34" width="7" height="26" rx="2" fill="{c}"/><rect x="26" y="34" width="7" height="26" rx="2" fill="{c}"/>'
            '<rect x="60" y="34" width="7" height="26" rx="2" fill="{c}"/><rect x="69" y="32" width="7" height="28" rx="2" fill="{c}"/>'
            '<path d="M13 17 C7 21 6 30 7 41" stroke="{c}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
            '<path d="M4.5 40 L9.5 40 L8.5 47 L4 46 Z" fill="{c}"/>'
            '<path d="M83 5 C83 1 86 -0.5 89 0.5 C87 1.5 86 3 86 5 Z" fill="{c}"/>'
            '<ellipse cx="77" cy="9" rx="5.5" ry="2.4" transform="rotate(-20 77 9)" fill="{c}"/>')
_SVG_CAPELO = ('<path d="M32 6 L62 19 L32 32 L2 19 Z" fill="{c}"/>'
               '<path d="M14 26 L14 40 C14 46 22 50 32 50 C42 50 50 46 50 40 L50 26 L32 34 Z" fill="{c}"/>'
               '<path d="M55 21 L55 40" stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>'
               '<circle cx="55" cy="43" r="3.2" fill="{c}"/>')
_SVG_GRAFICO = ('<rect x="4" y="34" width="13" height="24" rx="2" fill="{c}"/>'
                '<rect x="25" y="20" width="13" height="38" rx="2" fill="{c}"/>'
                '<rect x="46" y="4" width="13" height="54" rx="2" fill="{c}"/>')
_SVG_CASA = ('<path d="M32 6 L60 30 L52 30 L52 56 L38 56 L38 40 L26 40 L26 56 L12 56 L12 30 L4 30 Z" fill="{c}"/>')
_SVG_SETA = '<path d="M24 16 L40 32 L24 48" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

ICONES = {"inicio": (_SVG_CASA, "0 0 64 60"), "agricultura": (_SVG_PLANTA, "0 0 64 60"), "pecuaria": (_SVG_BOI, "0 0 100 60"),
          "eduagro": (_SVG_CAPELO, "0 0 64 56"), "dados": (_SVG_GRAFICO, "0 0 64 60"), "seta": (_SVG_SETA, "0 0 64 64")}


def icone(nome: str, cor: str = VERDE, classe: str = "") -> str:
    corpo, caixa = ICONES[nome]
    return (f'<svg class="{classe}" xmlns="http://www.w3.org/2000/svg" viewBox="{caixa}" aria-hidden="true">'
            f'{corpo.format(c=cor)}</svg>')


def _icone_url(nome: str, cor: str) -> str:
    return "url(\"data:image/svg+xml;utf8," + quote(icone(nome, cor)) + "\")"


def logotipo_svg() -> str:
    """Marca SafraTech: folhas douradas sobre as linhas do campo, com 'Safra' em branco e 'Tech' em dourado."""
    return (
        '<svg class="st-logo-marca" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80" aria-hidden="true">'
        f'<path d="M44 40 C38 26 24 20 8 22 C14 36 28 44 44 40 Z" fill="{DOURADO}"/>'
        f'<path d="M50 36 C52 18 66 6 88 4 C86 24 72 36 50 36 Z" fill="{DOURADO}"/>'
        f'<path d="M14 58 C40 40 76 34 112 38 C80 42 52 52 30 70 Z" fill="{DOURADO}"/>'
        f'<path d="M36 76 C58 58 84 50 114 50 C90 56 70 64 54 78 Z" fill="{DOURADO}"/>'
        '</svg>'
    )


@lru_cache(maxsize=1)
def _banner_base64() -> str:
    try:
        return base64.b64encode(BANNER.read_bytes()).decode("ascii")
    except OSError:  # sem a foto, o banner continua com o fundo verde
        return ""


# ---------------------------------------------------------------- CSS global
def _fundo_lateral() -> str:
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 260" preserveAspectRatio="none">'
           '<path d="M0 120 C90 70 200 55 300 60 L300 80 C200 78 100 100 0 160 Z" fill="#2C5A33" opacity="0.55"/>'
           f'<path d="M0 175 C80 120 190 95 300 92 L300 112 C190 118 90 150 10 260 L0 260 Z" fill="{DOURADO}" opacity="0.9"/>'
           f'<path d="M70 260 C130 190 210 150 300 140 L300 156 C220 170 150 205 110 260 Z" fill="{DOURADO}" opacity="0.8"/>'
           '</svg>')
    return "url(\"data:image/svg+xml;utf8," + quote(svg) + "\")"


def _ondas_rodape() -> str:
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 140" preserveAspectRatio="none">'
           '<path d="M0 140 C70 70 170 25 320 10 L320 140 Z" fill="#6E9470"/>'
           '<path d="M70 140 C130 90 220 55 320 45 L320 60 C230 72 150 105 100 140 Z" fill="#FFFFFF"/>'
           '<path d="M150 140 C200 110 260 92 320 86 L320 100 C270 106 220 120 182 140 Z" fill="#FFFFFF"/>'
           '</svg>')
    return "url(\"data:image/svg+xml;utf8," + quote(svg) + "\")"


ITENS_MENU = ["inicio", "agricultura", "pecuaria", "eduagro", "dados"]


def css_global() -> str:
    """Estilos do app inteiro. Começa com <style> (a interface simulada dos testes ignora blocos de estilo)."""
    icones_menu = "\n".join(
        f'[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] > label:nth-of-type({i + 1}) '
        f'div[data-testid="stMarkdownContainer"]::before {{background-image:{_icone_url(nome, "#FFFFFF")};}}'
        for i, nome in enumerate(ITENS_MENU))
    foto = _banner_base64()
    foto_css = f"background-image:url('data:image/jpeg;base64,{foto}');" if foto else ""
    return f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&display=swap');

html, body, .stApp, [data-testid="stMarkdownContainer"], button, input, textarea, select {{
    font-family: 'Outfit', 'Segoe UI', sans-serif;
}}
.stApp {{ background: #FFFFFF; color: {TEXTO}; }}
[data-testid="stHeader"] {{ background: transparent; }}
[data-testid="stDecoration"], [data-testid="stAppDeployButton"], [data-testid="stMainMenu"] {{ display: none !important; }}
.block-container, [data-testid="stMainBlockContainer"] {{ max-width: 1180px; padding-top: 2.4rem; padding-bottom: 2rem; }}

/* ---------------- barra lateral ---------------- */
[data-testid="stSidebar"] {{
    background-color: {VERDE} !important;
    background-image: {_fundo_lateral()};
    background-repeat: no-repeat; background-position: left bottom; background-size: 100% 240px;
    border-right: none;
}}
[data-testid="stSidebar"] > div:first-child {{ background: transparent; }}
[data-testid="stSidebarContent"] {{ padding-bottom: 240px; }}
[data-testid="stSidebar"] * {{ color: #FFFFFF; }}
.st-logo {{ text-align: center; padding: 0.6rem 0 1.6rem 0; }}
.st-logo-marca {{ width: 96px; height: 64px; display: block; margin: 0 auto 0.2rem auto; }}
.st-logo-nome {{ font-family: 'Outfit', sans-serif; font-weight: 700; font-size: 2.05rem; letter-spacing: -0.02em; line-height: 1; }}
.st-logo-nome .safra {{ color: #FFFFFF; }}
.st-logo-nome .tech {{ color: {DOURADO} !important; }}

[data-testid="stSidebar"] .st-key-nav_principal [data-testid="stWidgetLabel"] {{ display: none; }}
[data-testid="stSidebar"] .st-key-nav_principal, [data-testid="stSidebar"] .st-key-nav_principal .stRadio,
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] {{ width: 100% !important; }}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] {{ flex-direction: column; }}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] {{ gap: 0.55rem; width: 100%; }}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] > label {{
    display: flex; align-items: center; width: 100%; margin: 0; padding: 0.85rem 1.1rem;
    border-radius: 14px; cursor: pointer; background: transparent; transition: background 0.15s;
}}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] > label > div:first-child {{ display: none; }}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] > label:hover {{ background: rgba(255,255,255,0.07); }}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] > label:has(input:checked) {{
    background: {DOURADO}; box-shadow: 0 4px 14px rgba(0,0,0,0.18);
}}
[data-testid="stSidebar"] .st-key-nav_principal div[data-testid="stMarkdownContainer"] {{
    display: flex; align-items: center; gap: 1rem;
}}
[data-testid="stSidebar"] .st-key-nav_principal div[data-testid="stMarkdownContainer"]::before {{
    content: ""; flex: 0 0 34px; width: 34px; height: 28px;
    background-repeat: no-repeat; background-position: center; background-size: contain;
}}
[data-testid="stSidebar"] .st-key-nav_principal div[data-testid="stMarkdownContainer"] p {{
    font-size: 1.12rem; font-weight: 500; color: #FFFFFF !important; margin: 0;
}}
[data-testid="stSidebar"] .st-key-nav_principal div[role="radiogroup"] > label:has(input:checked) p {{ font-weight: 600; }}
{icones_menu}

/* ---------------- títulos das páginas ---------------- */
.st-ola {{ font-weight: 800; font-size: clamp(2.6rem, 5vw, 3.6rem); color: {VERDE}; line-height: 1; letter-spacing: -0.02em; }}
.st-boas-vindas {{ font-size: clamp(1.15rem, 2vw, 1.55rem); color: #3F463F; margin: 0.35rem 0 1.6rem 0; }}
.st-pagina-titulo {{ font-weight: 800; font-size: clamp(2rem, 4vw, 2.6rem); color: {VERDE}; line-height: 1.1; letter-spacing: -0.02em; }}
.st-pagina-sub {{ color: {CINZA_TEXTO}; font-size: 1.1rem; margin: 0.25rem 0 1.1rem 0; }}
h1, h2, h3, h4 {{ font-family: 'Outfit', sans-serif !important; color: {VERDE} !important; font-weight: 700 !important; }}
h1 {{ font-weight: 800 !important; }}

/* ---------------- banner ---------------- */
.st-banner {{
    position: relative; overflow: hidden; border-radius: 22px; height: clamp(190px, 21vw, 250px);
    background: linear-gradient(100deg, #0B2E16 0%, #123F20 45%, #1B4A28 100%);
    box-shadow: 0 8px 26px rgba(15,58,29,0.18); margin-bottom: 2.2rem;
}}
.st-banner-foto {{
    position: absolute; top: 0; right: 0; bottom: 0; width: 58%; {foto_css}
    background-size: cover; background-position: center 62%;
    clip-path: polygon(24% 0, 100% 0, 100% 100%, 4% 100%);
}}
.st-banner-foto::after {{
    content: ""; position: absolute; inset: 0;
    background: linear-gradient(90deg, rgba(15,58,29,0.55) 0%, rgba(15,58,29,0.0) 35%);
}}
.st-banner-faixa {{
    position: absolute; top: 0; right: 0; bottom: 0; width: 58%; background: {DOURADO};
    clip-path: polygon(21.6% 0, 24.2% 0, 4.2% 100%, 1.6% 100%);
}}
.st-banner-texto {{ position: absolute; left: clamp(1.5rem, 3.6vw, 2.8rem); top: 50%; transform: translateY(-50%); z-index: 2; }}
.st-banner-titulo {{ font-weight: 700; font-size: clamp(2.6rem, 5.6vw, 4.3rem); line-height: 1; letter-spacing: -0.03em; color: #FFFFFF; }}
.st-banner-titulo .tech {{ color: {DOURADO}; }}
.st-banner-frase {{ color: #FFFFFF; font-size: clamp(1.05rem, 1.9vw, 1.6rem); line-height: 1.22; margin-top: 0.7rem; }}
.st-banner-traco {{ display: block; width: 92px; height: 5px; border-radius: 3px; background: {DOURADO}; margin-top: 1.1rem; }}

/* ---------------- cartões da tela inicial ---------------- */
.st-cartao {{
    background: #FFFFFF; border: 1px solid {CINZA_BORDA}; border-bottom: 5px solid {DOURADO}; border-radius: 18px;
    padding: 1.7rem 1.9rem 1.6rem 1.9rem; min-height: 13.2rem; box-shadow: 0 2px 10px rgba(16,40,20,0.05);
    transition: transform 0.18s, box-shadow 0.18s; margin-bottom: 1.4rem;
}}
.st-cartao-topo {{ display: flex; justify-content: space-between; align-items: flex-start; height: 5.6rem; }}
.st-cartao-icone {{ height: 5.2rem; width: auto; max-width: 8.4rem; }}
.st-cartao-seta {{ width: 3.6rem; height: 3.6rem; border-radius: 50%; background: #E9EEE7; display: flex;
                   align-items: center; justify-content: center; flex: 0 0 auto; }}
.st-cartao-seta svg {{ width: 1.5rem; height: 1.5rem; }}
.st-cartao-titulo {{ font-weight: 700; font-size: clamp(1.5rem, 2.4vw, 2rem); color: {VERDE}; margin-top: 0.9rem; letter-spacing: -0.01em; }}
.st-cartao-texto {{ color: {CINZA_TEXTO}; font-size: clamp(1.05rem, 1.6vw, 1.32rem); line-height: 1.3; margin-top: 0.35rem; }}
[class*="st-key-cartao_"] {{ position: relative; }}
[class*="st-key-cartao_"]:hover .st-cartao {{ transform: translateY(-3px); box-shadow: 0 10px 26px rgba(16,40,20,0.10); }}
[class*="st-key-cartao_"] [data-testid="stElementContainer"]:has(.stButton),
[class*="st-key-cartao_"] .element-container:has(.stButton) {{
    position: absolute !important; inset: 0; z-index: 5; margin: 0; width: 100% !important; height: 100% !important;
}}
[class*="st-key-cartao_"] .stButton, [class*="st-key-cartao_"] .stButton > button {{
    width: 100% !important; height: 100% !important; opacity: 0; cursor: pointer;
}}

/* ---------------- rodapé ---------------- */
.st-rodape {{
    position: relative; overflow: hidden; display: flex; align-items: center; gap: 1.6rem;
    background-color: {CINZA_CLARO}; background-image: {_ondas_rodape()};
    background-repeat: no-repeat; background-position: right bottom; background-size: 34% 100%;
    border-radius: 18px; padding: 1.4rem 2.2rem; margin-top: 0.8rem;
}}
.st-rodape-folha {{ width: 3.4rem; height: 3.2rem; flex: 0 0 auto; }}
.st-rodape-divisor {{ width: 3px; align-self: stretch; background: {DOURADO}; border-radius: 2px; }}
.st-rodape-marca {{ font-weight: 700; font-size: clamp(1.5rem, 2.6vw, 2.1rem); color: {VERDE}; line-height: 1.05; }}
.st-rodape-marca .tech {{ color: {DOURADO}; }}
.st-rodape-frase {{ color: #3F463F; font-size: clamp(0.98rem, 1.5vw, 1.22rem); margin-top: 0.15rem; }}
.st-aviso-ia {{ color: {CINZA_TEXTO}; font-size: 0.78rem; text-align: center; margin-top: 0.8rem; }}

/* ---------------- submenus (Agricultura, Pecuária, EduAgro) ---------------- */
.st-key-nav_agricultura div[role="radiogroup"], .st-key-nav_pecuaria div[role="radiogroup"] {{ gap: 0.5rem; flex-wrap: wrap; }}
.st-key-nav_agricultura [data-testid="stWidgetLabel"], .st-key-nav_pecuaria [data-testid="stWidgetLabel"] {{ display: none; }}
.st-key-nav_agricultura div[role="radiogroup"] > label, .st-key-nav_pecuaria div[role="radiogroup"] > label {{
    border: 1px solid {CINZA_BORDA}; border-radius: 999px; padding: 0.5rem 1.15rem; margin: 0; background: #FFFFFF;
    cursor: pointer; transition: all 0.15s;
}}
.st-key-nav_agricultura div[role="radiogroup"] > label > div:first-child,
.st-key-nav_pecuaria div[role="radiogroup"] > label > div:first-child {{ display: none; }}
.st-key-nav_agricultura div[role="radiogroup"] > label:hover, .st-key-nav_pecuaria div[role="radiogroup"] > label:hover {{
    border-color: {DOURADO};
}}
.st-key-nav_agricultura div[role="radiogroup"] > label:has(input:checked),
.st-key-nav_pecuaria div[role="radiogroup"] > label:has(input:checked) {{ background: {VERDE}; border-color: {VERDE}; }}
.st-key-nav_agricultura div[role="radiogroup"] > label p, .st-key-nav_pecuaria div[role="radiogroup"] > label p {{
    font-weight: 600; color: {VERDE}; margin: 0;
}}
.st-key-nav_agricultura div[role="radiogroup"] > label:has(input:checked) p,
.st-key-nav_pecuaria div[role="radiogroup"] > label:has(input:checked) p {{ color: #FFFFFF !important; }}

/* ---------------- componentes padrão no tema claro ---------------- */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {{
    background: {VERDE} !important; color: #FFFFFF !important; border: 1px solid {VERDE} !important;
    border-radius: 10px !important; font-weight: 600 !important; transition: all 0.15s !important;
}}
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {{
    background: {VERDE_MEDIO} !important; border-color: {DOURADO} !important;
}}
.stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p {{ color: #FFFFFF !important; }}
[data-testid="stMetric"] {{
    background: #FFFFFF; border: 1px solid {CINZA_BORDA}; border-bottom: 3px solid {DOURADO}; border-radius: 14px;
    padding: 1rem 1.2rem !important;
}}
[data-testid="stMetricLabel"] p {{ color: {CINZA_TEXTO} !important; font-weight: 500; }}
[data-testid="stMetricValue"] {{ color: {VERDE} !important; font-weight: 700 !important; font-size: clamp(1.1rem, 1.5vw, 1.45rem) !important; }}
[data-testid="stExpander"] details {{ border: 1px solid {CINZA_BORDA} !important; border-radius: 12px !important; background: #FFFFFF; }}
hr {{ border-color: {CINZA_BORDA} !important; }}
.header-badge {{
    display: inline-block; background: {CINZA_CLARO}; color: {VERDE}; font-size: 0.72rem; font-weight: 700;
    letter-spacing: 0.12em; text-transform: uppercase; padding: 0.25rem 0.75rem; border-radius: 20px;
    border: 1px solid {DOURADO}; margin-bottom: 0.5rem;
}}

/* ---------------- celulares ---------------- */
@media (max-width: 640px) {{
    .block-container, [data-testid="stMainBlockContainer"] {{ padding-top: 3.4rem; padding-left: 1rem; padding-right: 1rem; }}
    .st-banner {{ height: 210px; }}
    .st-banner-foto {{ width: 100%; clip-path: none; }}
    .st-banner-foto::after {{ background: linear-gradient(90deg, rgba(11,46,22,0.92) 0%, rgba(11,46,22,0.55) 60%, rgba(11,46,22,0.25) 100%); }}
    .st-banner-faixa {{ display: none; }}
    .st-cartao {{ min-height: 0; padding: 1.3rem 1.4rem; margin-bottom: 0.6rem; }}
    .st-cartao-topo {{ height: 4.2rem; }}
    .st-cartao-icone {{ height: 3.9rem; }}
    .st-cartao-seta {{ width: 2.8rem; height: 2.8rem; }}
    .st-cartao-texto {{ max-width: none; }}
    .st-rodape {{ padding: 1.1rem 1.2rem; gap: 1rem; background-size: 45% 100%; }}
    .st-rodape-folha {{ width: 2.6rem; height: 2.4rem; }}
}}
</style>"""


# ---------------------------------------------------------------- blocos HTML
def logotipo_html() -> str:
    return (f'<div class="st-logo">{logotipo_svg()}'
            '<div class="st-logo-nome"><span class="safra">Safra</span><span class="tech">Tech</span></div></div>')


def saudacao_html() -> str:
    return '<div class="st-ola">Olá!</div><div class="st-boas-vindas">Bem-vindo ao SafraTech</div>'


def titulo_pagina_html(titulo: str, subtitulo: str) -> str:
    return f'<div class="st-pagina-titulo">{titulo}</div><div class="st-pagina-sub">{subtitulo}</div>'


def banner_html() -> str:
    return ('<div class="st-banner"><div class="st-banner-foto"></div><div class="st-banner-faixa"></div>'
            '<div class="st-banner-texto"><div class="st-banner-titulo">Safra<span class="tech">Tech</span></div>'
            '<div class="st-banner-frase">Tecnologia no campo,<br>produção no futuro.</div>'
            '<span class="st-banner-traco"></span></div></div>')


def cartao_html(icone_nome: str, titulo: str, texto: str) -> str:
    return (f'<div class="st-cartao"><div class="st-cartao-topo">{icone(icone_nome, VERDE, "st-cartao-icone")}'
            f'<span class="st-cartao-seta">{icone("seta", VERDE)}</span></div>'
            f'<div class="st-cartao-titulo">{titulo}</div><div class="st-cartao-texto">{texto}</div></div>')


def rodape_html() -> str:
    return (f'<div class="st-rodape">{icone("agricultura", VERDE, "st-rodape-folha")}<span class="st-rodape-divisor"></span>'
            '<div><div class="st-rodape-marca">Safra<span class="tech">Tech</span></div>'
            '<div class="st-rodape-frase">Mais conhecimento. Mais produtividade.</div></div></div>')
