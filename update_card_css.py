import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

new_card_css = """
    /* NOVO ESTILO: CARDS AZUL CLARO */
    .dark-price-card {
      background: linear-gradient(135deg, #eff6ff 0%, #ffffff 60%) !important;
      border: 1px solid #bfdbfe !important;
      border-radius: 16px !important;
      padding: 24px 28px !important;
      color: #0f172a !important;
    }
    .dark-price-card.featured-blue {
      border: 2px solid #3b82f6 !important;
      box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.2);
    }
    .dark-price-card .price-name {
      color: #0f172a !important;
      font-weight: 700 !important;
    }
    .dark-price-card .price-desc {
      color: #64748b !important;
    }
    .dark-price-card .price-features {
      color: #334155 !important;
    }
    .dark-price-card .price-amount {
      color: #0f172a !important;
    }
    .dark-price-card .price-amount span {
      color: #64748b !important;
    }
    .dark-price-card .btn {
      background: #3b82f6 !important;
      color: #fff !important;
      border-radius: 8px !important;
      padding: 10px 22px !important;
      border: none !important;
      font-weight: 600 !important;
      transition: background 0.2s;
    }
    .dark-price-card .btn:hover {
      background: #2563eb !important;
    }
"""

content = content.replace('</style>', new_card_css + '</style>')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Card styles updated.")
