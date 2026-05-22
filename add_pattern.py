import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add the body::before pattern with fade
css_to_add = """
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

content = content.replace('</style>', css_to_add + '</style>')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Pattern added.")
