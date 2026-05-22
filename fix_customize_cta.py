import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

fix_css = """
    /* CORREÇÃO DO CARD CUSTOMIZE-CTA PARA TEMA CLARO */
    .customize-cta {
      background: #ffffff !important;
      border: 1px solid #e2e8f0 !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }
    .customize-cta h3 { color: #0f172a !important; }
    .customize-cta p { color: #475569 !important; }
"""

content = content.replace("</style>", fix_css + "</style>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Card customized fixed.")
