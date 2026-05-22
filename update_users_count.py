import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace +8.000 with +15.000
content = content.replace("+8.000 usuários", "+15.000 usuários")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated 8000 to 15000 users.")
