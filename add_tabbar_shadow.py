import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

fix_tabbar_css = """
    /* AJUSTE LARGURA E SOMBRA TAB BAR */
    .tab-bar {
      width: fit-content !important;
      margin-left: auto !important;
      margin-right: auto !important;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.08), 0 8px 10px -6px rgba(0, 0, 0, 0.04) !important;
    }
"""

content = content.replace("/* AJUSTE LARGURA TAB BAR */\n    .tab-bar {\n      width: fit-content !important;\n      margin-left: auto !important;\n      margin-right: auto !important;\n    }", fix_tabbar_css.strip())

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("TabBar shadow added.")
