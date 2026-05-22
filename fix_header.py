import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

header_fix = """
    /* CORREÇÃO DO CABEÇALHO PARA TEMA CLARO */
    header {
      background: rgba(255, 255, 255, 0.6) !important;
      backdrop-filter: blur(16px) !important;
      -webkit-backdrop-filter: blur(16px) !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03) !important;
      border-bottom: none !important;
    }
"""

content = content.replace("</style>", header_fix + "</style>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Header fixed.")
