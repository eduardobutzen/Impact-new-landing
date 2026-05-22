import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace placeholders with the new mask images
content = content.replace("https://placehold.co/900x500/1a1a2e/ffffff?text=Antes", "https://impact.pm/assets/img/new_landing/mask1.png")
content = content.replace("https://placehold.co/900x500/16213e/ffffff?text=Depois", "https://impact.pm/assets/img/new_landing/mask2.png")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images successfully replaced.")
