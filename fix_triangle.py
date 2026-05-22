import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

triangle_fix_css = """
    /* Fix triangle divider color in dark mode */
    body.dark-theme .dark-divider::before {
      border-bottom-color: #161616 !important;
    }
  </style>
</head>
"""

content = content.replace("  </style>\n</head>", triangle_fix_css)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Triangle effect color fixed for dark mode.")
