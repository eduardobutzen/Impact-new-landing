import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

dark_section_fix = """
    /* Fix dark section contrast for triangle */
    body.dark-theme .dark-section {
      background: #161616 !important;
    }
  </style>
</head>
"""

content = content.replace("  </style>\n</head>", dark_section_fix)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Dark section triangle contrast fixed.")
