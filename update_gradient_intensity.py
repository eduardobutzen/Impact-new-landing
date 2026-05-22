import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_css = "background: linear-gradient(135deg, rgba(37, 99, 235, 0.08) 0%, #ffffff 40%) !important;"
new_css = "background: linear-gradient(135deg, rgba(37, 99, 235, 0.15) 0%, #ffffff 70%) !important;"

content = content.replace(old_css, new_css)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Gradient intensity increased.")
