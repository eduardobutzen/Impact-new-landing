import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Revert html, body background
old_body_css = """html, body { 
      background: linear-gradient(-45deg, #050505, #111a2c, #050505, #080f20); 
      background-size: 400% 400%; 
      animation: gradientBG 15s ease infinite; 
      color: #fff; 
      font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; 
      font-size: 16px; 
      line-height: 1.5; 
      margin: 0;
      min-height: 100vh;
    }
    @keyframes gradientBG {
      0% { background-position: 0% 50%; }
      50% { background-position: 100% 50%; }
      100% { background-position: 0% 50%; }
    }
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; width: 100%; height: 100%;
      background: radial-gradient(circle at 50% -20%, rgba(63, 135, 229, 0.15), transparent 70%);
      pointer-events: none;
      z-index: -1;
    }"""
new_body_css = "html, body { background: #0f0f0f; color: #fff; font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 16px; line-height: 1.5; }"
content = content.replace(old_body_css, new_body_css)

# 2. Revert dark-section
content = content.replace('background: transparent; padding-bottom: 2rem;', 'background: #0F0F0F; padding-bottom: 2rem;')

# 3. Revert footer glassmorphism
old_footer_css = "footer { background: rgba(20,20,20,0.5); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); padding: 2rem 1rem; border-top: 1px solid rgba(255,255,255,0.05); }"
new_footer_css = "footer { background: #141414; padding: 2rem 1rem; }"
content = content.replace(old_footer_css, new_footer_css)

# 4. Revert dark-divider
old_divider_css = ".dark-divider {\n      display: none;\n    }"
new_divider_css = ".dark-divider {\n      position: relative; background: transparent; margin-top: 180px;\n    }"
content = content.replace(old_divider_css, new_divider_css)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Background reverted.")
