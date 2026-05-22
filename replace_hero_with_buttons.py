import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add id="personalize"
# Find the section containing "Personalize o jogo do seu jeito"
section_regex = r'<section class="section">\s*<div class="container">\s*<p class="section-title">Personalize o jogo do seu jeito'
new_section = """<section class="section" id="personalize">
  <div class="container">
    <p class="section-title">Personalize o jogo do seu jeito"""
content = re.sub(section_regex, new_section, content)

# 2. Replace hero CTA
old_cta_regex = r'<div class="hero-cta">.*?Junte-se a nós hoje!.*?Junte-se a.*?</button>.*?</a>\s*</div>'

new_cta = """
      <div style="margin-top: 2.5rem; font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;">
        <!-- Botões -->
        <div style="display: flex; gap: 1rem; align-items: center; flex-wrap: wrap;">
          <a href="/profile" style="text-decoration: none;">
            <button style="padding: 12px 28px; border-radius: 8px; background: #2563eb; color: #fff; font-size: 15px; font-weight: 600; border: none; cursor: pointer; transition: background 0.2s; white-space: nowrap;" onmouseover="this.style.background='#1d4ed8'" onmouseout="this.style.background='#2563eb'">
              Junte-se a nós!
            </button>
          </a>
          <button onclick="document.getElementById('personalize').scrollIntoView({ behavior: 'smooth' })" style="padding: 12px 28px; border-radius: 8px; background: transparent; color: #2563eb; font-size: 15px; font-weight: 600; border: 2px solid #2563eb; cursor: pointer; transition: background 0.2s; white-space: nowrap;" onmouseover="this.style.background='rgba(37, 99, 235, 0.08)'" onmouseout="this.style.background='transparent'">
            Saiba mais
          </button>
        </div>

        <!-- Trust Badges -->
        <div style="display: flex; gap: 1.5rem; margin-top: 2rem; flex-wrap: wrap;">
          <div style="display: flex; align-items: center; gap: 8px;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
            <span style="color: #64748b; font-size: 14px; font-weight: 500;">Anti-ban</span>
          </div>
          <div style="display: flex; align-items: center; gap: 8px;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
            <span style="color: #64748b; font-size: 14px; font-weight: 500;">+8.000 usuários</span>
          </div>
          <div style="display: flex; align-items: center; gap: 8px;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            <span style="color: #64748b; font-size: 14px; font-weight: 500;">+12 influenciadores</span>
          </div>
        </div>
      </div>
"""

content = re.sub(old_cta_regex, new_cta.strip('\n'), content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated with dual buttons and trust badges.")
