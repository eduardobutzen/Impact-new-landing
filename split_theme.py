import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update global CSS
content = content.replace("html { background: #0f0f0f; overflow-x: hidden; }", "html { background: #f8fafc; overflow-x: hidden; }")
content = content.replace("color: #fff; font-family: Inter", "color: #0f172a; font-family: Inter")

# Note: many inline styles in the top section might have explicit color: #fff or rgba(255,255,255,x). 
# We need to change text colors in the top sections to dark.
# e.g. <p class="section-title" style="color:#fff;"> becomes style="color:#0f172a;"
# But wait, there is no explicit style="color:#fff;" on section titles unless I added them. Let's do a few safe replaces.
content = content.replace('style="color:rgba(255,255,255,0.6);"', 'style="color:rgba(15,23,42,0.6);"')
content = content.replace('color:rgba(255,255,255,0.6)', 'color:rgba(15,23,42,0.6)')
content = content.replace('style="color:#fff;"', 'style="color:#0f172a;"')

# 2. Revert Pricing Cards to Light Theme
old_cards_css = r'/\* NOVO ESTILO: CARDS ESCUROS \*/.*?(?=</style>)'
new_cards_css = """
    /* NOVO ESTILO: CARDS CLAROS */
    .dark-price-card {
      background: linear-gradient(135deg, #eff6ff 0%, #ffffff 60%) !important;
      border: 1px solid #bfdbfe !important;
      border-radius: 16px !important;
      padding: 24px 28px !important;
      color: #0f172a !important;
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
      color: #0f172a !important;
      font-weight: 700 !important;
    }
    .dark-price-card .price-desc {
      color: #64748b !important;
    }
    .dark-price-card .price-features {
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
      color: #334155 !important;
      margin-top: 20px;
    }
    .dark-price-card .price-features .blurred {
      color: rgba(15, 23, 42, 0.4) !important;
      filter: blur(1.5px) !important;
    }
    .dark-price-card .price-amount {
      color: #0f172a !important;
      margin-top: auto !important;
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
content = re.sub(old_cards_css, new_cards_css, content, flags=re.DOTALL)

# 3. Move background texture from body::before to .dark-section::before
# Remove body::before block
body_before_regex = r'body::before\s*\{[^}]+\}'
content = re.sub(body_before_regex, '', content)

# 4 & 5. Ensure .dark-section enforces dark theme and has pattern, and divider is correct
# Find .dark-section and .dark-divider in the CSS
# Wait, let's just append the dark-section rules
dark_section_rules = """
    .dark-section {
      position: relative;
      background: #0f0f0f !important;
      color: #ffffff !important;
      padding-bottom: 2rem;
      z-index: 0;
    }
    .dark-section::before {
      content: "";
      position: absolute;
      top: 0; left: 0; width: 100%; height: 100%;
      background-image: url('https://impact.pm/assets/img/bg_pattern.svg');
      background-repeat: repeat;
      background-position: center top;
      opacity: 0.15;
      pointer-events: none;
      z-index: -1;
    }
    .dark-section * {
      /* Re-ensure dark theme text */
    }
    .dark-divider::before {
      border-bottom: 40px solid #0f0f0f !important;
    }
"""
content = content.replace("</style>", dark_section_rules + "</style>")

# Wait, the global text replacement might have broken the dark section texts!
# E.g., style="color:#fff;" inside dark section became style="color:#0f172a;".
# We must fix inline styles INSIDE the dark section back to white!
# The dark section starts with <!-- DARK SECTION -->
parts = content.split("<!-- DARK SECTION -->")
if len(parts) == 2:
    top_part = parts[0]
    bottom_part = parts[1]
    # Revert the dark replacements inside bottom_part
    bottom_part = bottom_part.replace('color:rgba(15,23,42,0.6)', 'color:rgba(255,255,255,0.6)')
    bottom_part = bottom_part.replace('color:#0f172a', 'color:#fff')
    content = top_part + "<!-- DARK SECTION -->" + bottom_part

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Split theme applied.")
