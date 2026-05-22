import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the customize-cta background in the light theme section
old_css_regex = r'\.customize-cta\s*\{\s*background:\s*#ffffff\s*!important;\s*border:\s*1px solid #e2e8f0\s*!important;\s*box-shadow:.*?\s*\}'
new_css = """.customize-cta {
      background: linear-gradient(135deg, rgba(37, 99, 235, 0.08) 0%, #ffffff 40%) !important;
      border: 1px solid #bfdbfe !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
    }"""

content = re.sub(old_css_regex, new_css, content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Gradient added to customize-cta.")
