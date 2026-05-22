import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Swap mask1 and mask2
content = content.replace("mask1.png", "TEMP_MASK.png")
content = content.replace("mask2.png", "mask1.png")
content = content.replace("TEMP_MASK.png", "mask2.png")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Swapped mask1 and mask2.")
