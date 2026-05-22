import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove .customize-cta from the shared dark-theme block
old_block_regex = r'body\.dark-theme \.care-block,\s*body\.dark-theme \.compare-wrap,\s*body\.dark-theme \.customize-cta\s*\{'
new_block = "body.dark-theme .care-block,\n    body.dark-theme .compare-wrap {"
content = re.sub(old_block_regex, new_block, content)

# 2. Add specific .customize-cta dark mode styling before the closing </style>
dark_cta_css = """
    body.dark-theme .customize-cta {
      background: linear-gradient(to top, rgba(37, 99, 235, 0.15) 0%, #1a1a1a 70%) padding-box,
                  linear-gradient(to top, rgba(59, 130, 246, 0.5) 0%, rgba(255, 255, 255, 0.06) 70%) border-box !important;
      border: 1px solid transparent !important;
      box-shadow: none !important;
    }
  </style>
"""
content = content.replace("  </style>\n</head>", dark_cta_css + "\n</head>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Dark mode CTA effect added.")
