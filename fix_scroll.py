import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix overflow
old_css_html = "html { background: #0f0f0f; }"
new_css_html = "html { background: #0f0f0f; overflow-x: hidden; }"
content = content.replace(old_css_html, new_css_html)

old_css_body = "body { background: transparent; color: #fff; font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 16px; line-height: 1.5; position: relative; z-index: 0; }"
new_css_body = "body { background: transparent; color: #fff; font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 16px; line-height: 1.5; position: relative; z-index: 0; overflow-x: hidden; width: 100%; }"
content = content.replace(old_css_body, new_css_body)

# Add custom scrollbar
custom_scrollbar_css = """
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
      width: 10px;
      height: 10px;
    }
    ::-webkit-scrollbar-track {
      background: #0a0a0a;
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(255, 255, 255, 0.15);
      border-radius: 6px;
      border: 2px solid #0a0a0a;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(255, 255, 255, 0.3);
    }
    * {
      scrollbar-width: thin;
      scrollbar-color: rgba(255, 255, 255, 0.15) #0a0a0a;
    }
"""

content = content.replace("</style>", custom_scrollbar_css + "</style>")

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Scroll styles applied.")
