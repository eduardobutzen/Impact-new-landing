import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# I will use a robust regex to remove everything from /* NOVO ESTILO: CARDS AZUL CLARO */ to the end of style
# Wait, there's also /* Custom Scrollbar */ which might be after or before.
# Let's see the order I added things.
# I added Custom Scrollbar, then update_card_css added /* NOVO ESTILO: CARDS AZUL CLARO */ at the end of style.
# Then fix_card_bugs added /* CORREÇÃO DOS CARDS */ at the end of style.

# Instead of regex, I will just remove the known blocks.
# It's easier to regex from /* NOVO ESTILO: CARDS AZUL CLARO */ up to </style> and then add it back with the dark style, preserving anything else. But wait! Did I add Custom Scrollbar before or after?
# In `fix_scroll.py`: content.replace("</style>", custom_scrollbar_css + "</style>")
# In `update_card_css.py`: content.replace("</style>", new_card_css + "</style>") -> so it came after scrollbar!
# In `fix_card_bugs.py`: content.replace("</style>", fixes_css + "</style>") -> so it came after card css!

# Let's just remove anything starting from /* NOVO ESTILO: CARDS AZUL CLARO */ up to </style>
pattern = r'/\* NOVO ESTILO: CARDS AZUL CLARO \*/.*?(?=</style>)'
content = re.sub(pattern, '', content, flags=re.DOTALL)

# And also remove /* CORREÇÃO DOS CARDS */ just in case it's lingering
pattern2 = r'/\* CORREÇÃO DOS CARDS \*/.*?(?=</style>)'
content = re.sub(pattern2, '', content, flags=re.DOTALL)

new_dark_css = """
    /* NOVO ESTILO: CARDS ESCUROS */
    .dark-price-card {
      background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%) !important;
      border: 1px solid #334155 !important;
      border-radius: 16px !important;
      padding: 24px 28px !important;
      color: #f8fafc !important;
      height: auto !important;
      min-height: 24rem !important;
    }
    .dark-price-card.featured-blue {
      border: 2px solid #3b82f6 !important;
      box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.2);
    }
    .dark-price-card .price-card-inner {
      flex: 1;
      display: flex;
      flex-direction: column;
    }
    .dark-price-card .price-name {
      color: #f8fafc !important;
      font-weight: 700 !important;
    }
    .dark-price-card .price-desc {
      color: #94a3b8 !important;
    }
    .dark-price-card .price-features {
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
      color: #cbd5e1 !important;
      margin-top: 20px;
    }
    .dark-price-card .price-features .blurred {
      color: rgba(248, 250, 252, 0.3) !important;
      filter: blur(1.5px) !important;
    }
    .dark-price-card .price-amount {
      color: #f8fafc !important;
      margin-top: auto !important;
    }
    .dark-price-card .price-amount span {
      color: #94a3b8 !important;
    }
    .dark-price-card .btn {
      background: #3b82f6 !important;
      color: #ffffff !important;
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

content = content.replace('</style>', new_dark_css + '</style>')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Dark cards applied.")
