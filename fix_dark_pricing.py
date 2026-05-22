import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

additional_dark_css = """
    /* Fix customize-cta text */
    body.dark-theme .customize-cta h3 { color: #ffffff !important; }
    body.dark-theme .customize-cta p { color: rgba(255, 255, 255, 0.6) !important; }
    
    /* Revert pricing cards to dark */
    body.dark-theme .dark-price-card {
      background: linear-gradient(to bottom, #1a1a1a, #121212) !important;
      border: 1px solid rgba(255,255,255,0.06) !important;
      color: #ffffff !important;
    }
    body.dark-theme .dark-price-card.featured-blue {
      background: linear-gradient(to bottom, rgba(59, 130, 246, 0.1), #121212) !important;
      border: 1px solid #3b82f6 !important;
    }
    body.dark-theme .dark-price-card .price-name,
    body.dark-theme .dark-price-card .price-amount {
      color: #ffffff !important;
    }
    body.dark-theme .dark-price-card .price-desc,
    body.dark-theme .dark-price-card .price-amount span {
      color: rgba(255,255,255,0.6) !important;
    }
    body.dark-theme .dark-price-card .price-features {
      color: rgba(255,255,255,0.8) !important;
    }
    body.dark-theme .dark-price-card .price-features .blurred {
      color: rgba(255, 255, 255, 0.2) !important;
    }
  </style>
</head>
"""

content = content.replace("  </style>\n</head>", additional_dark_css)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Pricing cards dark theme CSS added.")
