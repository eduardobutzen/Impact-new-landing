import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the buttons
old_buttons = """<a href="/login"><button class="btn btn-dark" style="padding: 8px 16px; font-size: 0.875rem;">Login</button></a>
      <a href="/register"><button class="btn btn-blue" style="padding: 8px 16px; font-size: 0.875rem;">Register</button></a>"""
new_buttons = """<a href="/register"><button class="btn btn-blue" style="padding: 8px 16px; font-size: 0.875rem; border-radius: 8px; font-weight: 600;">Junte-se a nós</button></a>"""

content = content.replace(old_buttons, new_buttons)

# Remove the logo filter
content = content.replace("filter: brightness(0); /* Make white logo black */", "/* filter removed */")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updates applied.")
