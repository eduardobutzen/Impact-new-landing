import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

regex = r'<div class="hero-stats">\s*<div class="hero-stat">[\s\S]*?12 influenciadores</p>\s*</div>\s*</div>\s*</div>\n*'

content = re.sub(regex, '', content)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Hero stats removed.")
