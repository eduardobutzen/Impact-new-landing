import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

fix_tabbar_css = """
    /* AJUSTE LARGURA TAB BAR */
    .tab-bar {
      width: fit-content !important;
      margin-left: auto !important;
      margin-right: auto !important;
    }
"""

content = content.replace("</style>", fix_tabbar_css + "</style>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("TabBar width fixed.")
