import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

light_theme_overrides = """
    /* OVERRIDES PARA ELEMENTOS NA PARTE CLARA */
    .care-block {
      background: #ffffff !important;
      border: 1px solid #e2e8f0 !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }
    .care-block h3, .care-block strong {
      color: #0f172a !important;
    }
    .care-block p {
      color: #64748b !important;
    }
    .compare-wrap {
      background: #ffffff !important;
      border: 1px solid #e2e8f0 !important;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.05) !important;
    }
    .lang-btn {
      border: 1px solid #cbd5e1 !important;
      color: #0f172a !important;
    }
    .lang-btn:hover {
      background: #f1f5f9 !important;
    }
    .btn-dark {
      background: #ffffff !important;
      border: 1px solid #cbd5e1 !important;
      color: #0f172a !important;
      box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05) !important;
    }
    .btn-dark:hover {
      background: #f8fafc !important;
      border-color: #94a3b8 !important;
    }
    .tab-bar {
      background: #f1f5f9 !important;
      border: 1px solid #e2e8f0 !important;
      padding: 4px !important;
    }
    .tab {
      color: #64748b !important;
    }
    .tab.active {
      background: #3b82f6 !important;
      color: #ffffff !important;
      box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1) !important;
    }
    .header-inner a, .header-inner span.sep {
      color: #475569 !important;
    }
    .header-inner a:hover {
      color: #0f172a !important;
    }
    .logo {
      filter: invert(1) hue-rotate(180deg); /* If the logo is white, this will make it dark! */
    }
"""

content = content.replace("</style>", light_theme_overrides + "</style>")

# Wait, if logo is an image, invert might ruin its colors if it's not strictly black/white.
# The logo is `https://impact.pm/assets/img/logo.png`. It is likely a white logo.
# I'll let `invert(1)` run. If it's blue, `hue-rotate(180deg)` brings it back to roughly blue.
# Actually, wait, it's safer to just use brightness(0) to make it pure black, or not touch it.
# Let's use `brightness(0)`.
content = content.replace('filter: invert(1) hue-rotate(180deg); /* If the logo is white, this will make it dark! */', 'filter: brightness(0); /* Make white logo black */')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Light theme elements adapted.")
