import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Increase gap in hero-inner
old_hero_media = '@media(min-width: 768px) { .hero-inner { grid-template-columns: 1fr 1fr; } }'
new_hero_media = '@media(min-width: 768px) { .hero-inner { grid-template-columns: 1fr 1fr; gap: 4rem; } }\n    @media(min-width: 1024px) { .hero-inner { gap: 8rem; } }'
content = content.replace(old_hero_media, new_hero_media)

# Increase gap between Login and Register buttons
content = content.replace('<div class="auth-btns" style="display: flex; gap: 0.5rem;">', '<div class="auth-btns" style="display: flex; gap: 1.5rem;">')

# Ensure header-inner stretches to fill the space
# Usually space-between is enough, but just to be sure we can set flex: 1 for header-left if needed, but space-between already pushes auth-btns to the right. Let's just increase the max-width if they wanted it further right, or it's just the gap.
# I'll also add margin-left: auto; to auth-btns just to be absolutely certain it's pushed right.
content = content.replace('<div class="auth-btns" style="display: flex; gap: 1.5rem;">', '<div class="auth-btns" style="display: flex; gap: 1.5rem; margin-left: auto;">')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Spacing fixed.")
