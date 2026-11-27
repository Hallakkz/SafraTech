"""Estilo visual do EduAgro AI — segue a identidade do SafraTech (verde-escuro, branco, dourado e cinza-claro, definida em
utils/tema.py), com cartões claros e o destaque dourado do módulo de ensino."""

CSS_EDUAGRO = """
<style>
.edu-hero {background:linear-gradient(100deg,#0B2E16 0%,#123F20 55%,#1B4A28 100%);border-radius:20px;
           padding:1.3rem 1.6rem;margin:0.2rem 0 1rem 0;border-bottom:4px solid #E0AE33;
           box-shadow:0 6px 22px rgba(15,58,29,0.16)}
.edu-hero h2 {font-family:'Outfit',sans-serif !important;margin:0 0 0.25rem 0 !important;font-size:1.55rem !important;
              color:#FFFFFF !important}
.edu-hero p {color:#E4ECE4;margin:0;font-size:0.98rem}
.edu-selo {display:inline-block;font-size:0.7rem;font-weight:700;letter-spacing:0.12em;
           text-transform:uppercase;padding:0.2rem 0.75rem;border-radius:20px;margin-bottom:0.5rem;
           color:#0F3A1D;background:#E0AE33}
.edu-card {background:#FFFFFF;border:1px solid #E4E6E1;border-bottom:4px solid #E0AE33;border-radius:16px;
           padding:0.95rem 1.1rem;margin-bottom:0.7rem;min-height:9.5rem;box-shadow:0 2px 10px rgba(16,40,20,0.05)}
.edu-card h4 {color:#0F3A1D !important;margin:0 0 0.25rem 0;font-size:1.05rem}
.edu-card .meta {color:#5B625B;font-size:0.8rem;letter-spacing:0.02em}
.edu-card .desc {color:#2F382F;font-size:0.9rem;margin-top:0.35rem}
.edu-tag {display:inline-block;font-size:0.72rem;padding:0.1rem 0.55rem;border-radius:10px;border:1px solid #9DB59F;
          color:#0F3A1D;margin:0 0.25rem 0.25rem 0;background:#F1F2EF}
.edu-tag.banco {border-color:#1E5631;background:#E7F0E8}
.edu-tag.ia {border-color:#E0AE33;color:#6B4E00;background:#FBF3DD}
.edu-tag.hipotetico {border-color:#EF8A2B;color:#8A4300;background:#FDEEDC}
.edu-tag.alerta {border-color:#D9534F;color:#8E1F1B;background:#FBE5E4}
.edu-ref {border-left:3px solid #E0AE33;padding:0.4rem 0.75rem;margin:0.35rem 0;background:#F6F7F4;
          border-radius:0 10px 10px 0;font-size:0.88rem;color:#2F382F}
.edu-ref b {color:#0F3A1D}
.edu-ref .fonte {color:#5B625B;font-size:0.78rem}
.edu-legenda {font-size:0.8rem;color:#5B625B}
[data-testid="stChatMessage"] {background:#F6F7F4;border:1px solid #E4E6E1;border-radius:16px;padding:0.6rem 0.9rem}
[data-testid="stChatMessage"] h3 {font-size:1.05rem !important;margin-top:0.6rem !important}
.st-key-edu_secao div[role="radiogroup"] {gap:0.5rem;flex-wrap:wrap}
.st-key-edu_secao div[role="radiogroup"] > label {border:1px solid #E4E6E1;border-radius:999px;padding:0.45rem 1.1rem;
          background:#FFFFFF;margin:0}
.st-key-edu_secao div[role="radiogroup"] > label > div:first-child {display:none}
.st-key-edu_secao div[role="radiogroup"] label p {font-weight:600;color:#0F3A1D !important;margin:0}
.st-key-edu_secao div[role="radiogroup"] > label:has(input:checked) {border-color:#0F3A1D;background:#0F3A1D}
.st-key-edu_secao div[role="radiogroup"] > label:has(input:checked) p {color:#FFFFFF !important}
</style>
"""

# Mantido por compatibilidade: o destaque do item EduAgro IA agora faz parte do menu lateral (utils/tema.py).
CSS_MENU_DESTAQUE = ""
