import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

fixes = {
    'contpt-BRt': 'content',
    'justify-contpt-BRt': 'justify-content',
    'space-betwept-BR': 'space-between',
    'transparpt-BRt': 'transparent',
    'contpt-BRt-box': 'content-box',
    'hiddpt-BR': 'hidden',
    'linear-gradipt-BRt': 'linear-gradient',
    'accpt-BRt': 'accent',
    'protegpt-BRdo': 'protegendo',
    'banimpt-BRtos': 'banimentos',
    'influpt-BRciadores': 'influenciadores',
    'despt-BRvolvedores': 'desenvolvedores',
    'oponpt-BRte': 'oponente'
}

for bad, good in fixes.items():
    content = content.replace(bad, good)

# Fix active tab color to make it look great
content = content.replace('.tab.active { background: #0f0f0f; color: #fff; }', '.tab.active { background: #3F87E5; color: #fff; }')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("CSS fixed.")
