import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the body::before CSS block to remove the mask (fade)
old_css = """
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; width: 100%; height: 100%;
      background-image: url('https://impact.pm/assets/img/bg_pattern.svg');
      background-repeat: repeat;
      background-position: center top;
      opacity: 0.15;
      pointer-events: none;
      z-index: -1;
      -webkit-mask-image: linear-gradient(to bottom, rgba(0,0,0,1) 0%, rgba(0,0,0,0) 100%);
      mask-image: linear-gradient(to bottom, rgba(0,0,0,1) 0%, rgba(0,0,0,0) 100%);
    }
"""

new_css = """
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; width: 100%; height: 100%;
      background-image: url('https://impact.pm/assets/img/bg_pattern.svg');
      background-repeat: repeat;
      background-position: center top;
      opacity: 0.15;
      pointer-events: none;
      z-index: -1;
    }
"""

content = content.replace(old_css, new_css)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fade removed.")
