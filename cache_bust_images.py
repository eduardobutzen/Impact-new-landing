import re
import time

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add cache-busting parameter to mask1 and mask2
timestamp = str(int(time.time()))

content = re.sub(r'mask1\.png(\?v=\d+)?', f'mask1.png?v={timestamp}', content)
content = re.sub(r'mask2\.png(\?v=\d+)?', f'mask2.png?v={timestamp}', content)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Cache busting added to mask images.")
