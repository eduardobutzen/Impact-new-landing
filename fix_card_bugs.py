import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

fixes_css = """
    /* CORREÇÃO DOS CARDS */
    .dark-price-card {
      height: auto !important;
      min-height: 24rem !important;
    }
    .dark-price-card .price-features {
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    .dark-price-card .price-features .blurred {
      color: rgba(15, 23, 42, 0.4) !important;
      filter: blur(1.5px) !important;
    }
    .dark-price-card .price-card-inner {
      flex: 1;
      display: flex;
      flex-direction: column;
    }
"""

content = content.replace("</style>", fixes_css + "</style>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Card bugs fixed.")
