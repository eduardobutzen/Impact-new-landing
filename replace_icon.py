import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

pattern = r'(<div class="care-block"[^>]*>\s*)<svg.*?</svg>(\s*<h3>Estabilidade</h3>)'
new_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" style="width: 32px; height: 32px;"><path d="M4.5 3.75a3 3 0 00-3 3v.75h21v-.75a3 3 0 00-3-3h-15z" /><path fill-rule="evenodd" d="M22.5 9.75h-21v7.5a3 3 0 003 3h15a3 3 0 003-3v-7.5zm-18 3.75a.75.75 0 01.75-.75h6a.75.75 0 010 1.5h-6a.75.75 0 01-.75-.75zm12.75 0a.75.75 0 11-1.5 0 .75.75 0 011.5 0z" clip-rule="evenodd" /></svg>'
replacement = r'\1' + new_svg + r'\2'

content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Icon replaced.")
