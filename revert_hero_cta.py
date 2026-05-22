import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_regex = r'<link href="https://fonts.googleapis.com/css2\?family=Inter.*?rel="stylesheet">\s*<div class="hero-cta".*?Junte-se a nós.*?</button>\s*</a>\s*</div>'

new_html = """      <div class="hero-cta">
        <p style="font-size:1.125rem;font-weight:500;">Junte-se a nós hoje!</p>
        <p style="margin-top:12px;font-size:1rem;color:rgba(15,23,42,0.6);">Apenas alguns cliques nos separam, então vamos jogar juntos!</p>
        <a href="/profile"><button class="btn btn-blue">Junte-se a nós!</button></a>
      </div>"""

content = re.sub(old_regex, new_html, content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Hero CTA reverted.")
