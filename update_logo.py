import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_logo = "https://impact.pm/assets/img/logo.png"
new_logo = "https://impact.pm/forum/data/assets/logo/impact_v3_logo_loader.png"

content = content.replace(old_logo, new_logo)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Logo updated.")
