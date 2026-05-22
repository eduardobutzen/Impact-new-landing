import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the image
content = content.replace(
    'https://impact.pm/assets/img/new_landing/personagem2_azul.png',
    'https://impact.pm/assets/img/new_landing/personagem3.png'
)

# Increase gap in hero-inner even more
old_hero_media = '@media(min-width: 768px) { .hero-inner { grid-template-columns: 1fr 1fr; gap: 4rem; } }\n    @media(min-width: 1024px) { .hero-inner { gap: 8rem; } }'
new_hero_media = '@media(min-width: 768px) { .hero-inner { grid-template-columns: 1fr 1fr; gap: 6rem; } }\n    @media(min-width: 1024px) { .hero-inner { gap: 14rem; } }'
content = content.replace(old_hero_media, new_hero_media)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Spacing and image updated.")
