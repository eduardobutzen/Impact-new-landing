import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_regex = r'<div class="hero-cta">\s*<p.*?Junte-se a.*?hoje!</p>.*?<button.*?Junte-se a.*?</button>.*?</div>'

new_html = """
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&display=swap" rel="stylesheet">

<div class="hero-cta" style="
  width: 100%;
  max-width: 520px;
  background: #ffffff;
  border-radius: 14px;
  border: 1px solid #bfdbfe;
  padding: 1.75rem 2rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1.5rem;
  position: relative;
  overflow: hidden;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  margin-top: 1.5rem;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
">

  <!-- efeito glow azul -->
  <div style="
    position: absolute;
    bottom: -80px; right: -80px;
    width: 280px; height: 280px;
    border-radius: 50%;
    background: radial-gradient(circle, #93c5fd 0%, #bfdbfe 40%, transparent 70%);
    opacity: 0.7;
    pointer-events: none;
  "></div>

  <!-- texto -->
  <div style="position: relative; z-index: 1;">
    <h2 style="font-size: 17px; font-weight: 800; color: #0F172A; margin: 0 0 6px;">
      Junte-se a nós hoje!
    </h2>
    <p style="font-size: 13px; color: #94a3b8; margin: 0; line-height: 1.5; font-weight: 400;">
      Apenas alguns cliques nos separam — vamos jogar juntos!
    </p>
  </div>

  <!-- botão -->
  <a href="/profile" style="text-decoration: none; display: inline-block;">
    <button style="
      flex-shrink: 0;
      position: relative;
      z-index: 1;
      padding: 11px 22px;
      border-radius: 8px;
      background: #2563eb;
      color: #fff;
      font-size: 14px;
      font-weight: 600;
      border: none;
      cursor: pointer;
      white-space: nowrap;
    "
      onmouseover="this.style.background='#1d4ed8'"
      onmouseout="this.style.background='#2563eb'"
    >
      Junte-se a nós!
    </button>
  </a>

</div>
""".strip()

content = re.sub(old_regex, new_html, content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Hero CTA replaced with the new beautiful card.")
