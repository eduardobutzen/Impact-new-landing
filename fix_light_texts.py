import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

more_light_overrides = """
    /* CORREÇÕES EXTRAS DE TEXTO BRANCO NA PARTE CLARA */
    .hero-title { color: #0f172a !important; }
    .hero-subtitle { color: #475569 !important; }
    .hero-cta { background: #ffffff !important; border: 1px solid #e2e8f0 !important; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important; }
    .hero-cta h3 { color: #0f172a !important; }
    .hero-cta p { color: #475569 !important; }
    .hero-stat-label { color: #475569 !important; }
    .hero-stat-label svg { color: #3b82f6 !important; }
    .hero-stat-nums p { color: #0f172a !important; }

    .section-title { color: #0f172a !important; }
    .section-sub { color: #475569 !important; }
    .dark-section .section-title { color: #ffffff !important; }
    .dark-section .section-sub { color: rgba(255,255,255,0.6) !important; }

    .care-block svg { color: #3b82f6 !important; }
"""

content = content.replace("</style>", more_light_overrides + "</style>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Light texts fixed.")
