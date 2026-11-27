import sys
from functools import partial
from pathlib import Path

import pandas as pd
import streamlit as st

# Raiz do projeto no sys.path (permite `streamlit run main.py` de qualquer pasta)
RAIZ = Path(__file__).resolve().parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

try:  # .env opcional (as senhas ficam fora do código)
    from dotenv import load_dotenv
    load_dotenv(RAIZ / ".env")
except ImportError:
    pass

from database import connections
from modules import diagnostico_nutricional, diagnostico_solo, simulacao_plantio
from modules.pecuaria import compra, desempenho, rentabilidade
from modules._comum import CSS_EXTRA, tabela
from utils import historico, tema
from utils.textos import tr

st.set_page_config(page_title="SafraTech", page_icon="🌱", layout="wide", initial_sidebar_state="auto")

# -------------------------
# ESTILO VISUAL (identidade SafraTech: verde-escuro, branco, dourado e cinza-claro — utils/tema.py)
# -------------------------
st.markdown(tema.css_global(), unsafe_allow_html=True)
st.markdown(CSS_EXTRA, unsafe_allow_html=True)

# -------------------------
# CONEXÕES COM OS BANCOS (URLs em variáveis de ambiente ou st.secrets — nunca no código)
# -------------------------
try:
    connections.configurar_segredos(dict(st.secrets))
except Exception:
    pass


@st.cache_data(ttl=60, show_spinner=False)
def status_bancos():
    return [connections.verificar(chave) for chave in connections.BANCOS]


# -------------------------
# NAVEGAÇÃO
# Barra lateral: Início, Agricultura, Pecuária, EduAgro IA e Dados.
# Agricultura: Solo, Nutricional e Plantio. Pecuária: Compra, Desempenho e Rentabilidade.
# -------------------------
MENU_PRINCIPAL = ["Início", "Agricultura", "Pecuária", "EduAgro IA", "Dados"]
INICIO, AGRICULTURA, PECUARIA, EDUAGRO, DADOS = range(len(MENU_PRINCIPAL))
MENU_AGRICULTURA = ["Diagnóstico do Solo", "Diagnóstico Nutricional", "Simulação de Plantio"]
MENU_PECUARIA = ["Análise de Viabilidade de Compra", "Diagnóstico de Desempenho do Rebanho", "Simulador de Rentabilidade"]

CARTOES = [  # (destino, ícone, título, texto) — exatamente os quatro cartões da tela inicial
    (AGRICULTURA, "agricultura", "Agricultura", "Diagnostique e planeje<br>suas lavouras"),
    (PECUARIA, "pecuaria", "Pecuária", "Avalie e cuide do<br>seu rebanho"),
    (EDUAGRO, "eduagro", "EduAgro IA", "Aprenda e tire suas<br>dúvidas"),
    (DADOS, "dados", "Dados", "Acompanhe seus<br>resultados"),
]
NOMES_MODULOS = {"solo": "Diagnóstico do Solo", "nutricao": "Diagnóstico Nutricional", "plantio": "Simulação de Plantio",
                 "pecuaria_compra": "Análise de Viabilidade de Compra",
                 "pecuaria_desempenho": "Diagnóstico de Desempenho do Rebanho",
                 "pecuaria_rentabilidade": "Simulador de Rentabilidade"}


def _ir_para(destino: int):
    st.session_state["nav_principal"] = destino


def _lembrar(chave: str):
    st.session_state[f"_ultima_{chave}"] = st.session_state[chave]


def submenu(chave: str, opcoes: list[str]) -> int:
    """Seletor das páginas de uma área; lembra a última página aberta quando o usuário volta à área."""
    if chave not in st.session_state:
        st.session_state[chave] = st.session_state.get(f"_ultima_{chave}", 0)
    return st.radio("Página", list(range(len(opcoes))), format_func=lambda i: opcoes[i], horizontal=True, key=chave,
                    label_visibility="collapsed", on_change=partial(_lembrar, chave))


def cabecalho(titulo: str, subtitulo: str):
    st.markdown(tema.titulo_pagina_html(titulo, subtitulo), unsafe_allow_html=True)


# -------------------------
# PÁGINAS
# -------------------------
def pagina_inicio():
    st.markdown(tema.saudacao_html(), unsafe_allow_html=True)
    st.markdown(tema.banner_html(), unsafe_allow_html=True)
    for linha in (CARTOES[:2], CARTOES[2:]):
        colunas = st.columns(2, gap="medium")
        for coluna, (destino, icone, titulo, texto) in zip(colunas, linha):
            with coluna:
                with st.container(key=f"cartao_{icone}"):
                    st.markdown(tema.cartao_html(icone, titulo, texto), unsafe_allow_html=True)
                    st.button(f"Abrir {titulo}", key=f"abrir_{icone}", on_click=_ir_para, args=(destino,))


def pagina_agricultura():
    cabecalho("Agricultura", "Diagnostique e planeje suas lavouras")
    pagina = submenu("nav_agricultura", MENU_AGRICULTURA)
    if pagina == 0:
        diagnostico_solo.render()          # solo_database
    elif pagina == 1:
        diagnostico_nutricional.render()   # nutricao_database
    else:
        simulacao_plantio.render()         # plantio_database / ZARC


def pagina_pecuaria():
    cabecalho("Pecuária", "Avalie e cuide do seu rebanho")
    pagina = submenu("nav_pecuaria", MENU_PECUARIA)
    if pagina == 0:
        compra.render()          # pecuaria_compra_database
    elif pagina == 1:
        desempenho.render()      # pecuaria_desempenho_database
    else:
        rentabilidade.render()   # pecuaria_rentabilidade_database


def pagina_eduagro():
    # EduAgro AI: importado só quando aberto, para que uma falha nele nunca afete os demais módulos
    try:
        from modules.eduagro_ai import interface as eduagro
    except Exception as erro:  # pragma: no cover
        st.error(f"Não foi possível carregar o EduAgro AI: {type(erro).__name__}: {erro}")
    else:
        eduagro.render()


def pagina_dados():
    cabecalho("Dados", "Acompanhe seus resultados")
    st.subheader(f"🗄️ {tr('db_status')}")
    colunas = st.columns(2, gap="medium")
    for coluna, (titulo_area, chave_area) in zip(colunas, (("Agricultura", "agricultura"), ("Pecuária", "pecuaria"))):
        with coluna:
            st.markdown(f"**{titulo_area}**")
            for s in status_bancos():   # situação de cada banco (verificada individualmente)
                if connections.BANCOS[s.chave].get("area") != chave_area:
                    continue
                icone = "🟢" if s.disponivel else "🔴"
                st.markdown(f"{icone} {connections.BANCOS[s.chave]['nome']} — {tr('db_ok') if s.disponivel else tr('db_fail')}")
                if not s.disponivel:
                    st.caption(s.mensagem)
    st.subheader(tr("history"))
    itens = historico.listar(st.session_state)
    if not itens:
        st.caption(tr("history_empty"))
        return
    tabela(pd.DataFrame([{"data/hora": i["data_hora"], "módulo": NOMES_MODULOS.get(i["modulo"], i["modulo"]),
                          **{k: v for k, v in i["resumo"].items() if not isinstance(v, (dict, list))}} for i in itens]))


# -------------------------
# INTERFACE
# -------------------------
st.sidebar.markdown(tema.logotipo_html(), unsafe_allow_html=True)
pagina_principal = st.sidebar.radio("Menu", list(range(len(MENU_PRINCIPAL))), format_func=lambda i: MENU_PRINCIPAL[i],
                                    key="nav_principal", label_visibility="collapsed")

[pagina_inicio, pagina_agricultura, pagina_pecuaria, pagina_eduagro, pagina_dados][pagina_principal]()

st.markdown(tema.rodape_html(), unsafe_allow_html=True)
st.caption("A SafraTech IA não é humana. Pode cometer erros.")
