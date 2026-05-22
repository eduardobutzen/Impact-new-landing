import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

fixes = {
    'subscript-BRion': 'subscription',
    'currpt-BRtColor': 'currentColor',
    'invpt-BRtário': 'inventário',
    'Agpt-BRtes': 'Agentes',
    'Mpt-BRsal': 'Mensal',
    'bpt-BRefício': 'benefício',
    'Exatampt-BRte': 'Exatamente',
    'facilmpt-BRte': 'facilmente',
    'efetivampt-BRte': 'efetivamente',
    'agressivampt-BRte': 'agressivamente',
    'movimpt-BRtos': 'movimentos',
    'automaticampt-BRte': 'automaticamente',
    'cpt-BRter': 'center',
    'Respondpt-BRdo': 'Respondendo',
    'vantagpt-BRs': 'vantagens',
    'consistpt-BRte': 'consistente',
    'continuampt-BRte': 'continuamente',
    'Absolutampt-BRte': 'Absolutamente',
    'ppt-BRsando': 'pensando',
    'Revpt-BRdedores': 'Revendedores',
    '<script-BR>': '<script>',
    '</script-BR>': '</script>',
    'documpt-BRt': 'document',
    'getElempt-BRtById': 'getElementById',
    'addEvpt-BRtListpt-BRer': 'addEventListener',
    'oppt-BR': 'open',
    'querySelecionarorAll': 'querySelectorAll',
    'convpt-BRiência': 'conveniência',
    'Appt-BRas': 'Apenas',
    'pt-BRtão': 'então',
    'excelpt-BRte': 'excelente',
    'clipt-BRtes': 'clientes',
    'spt-BRdo': 'sendo',
    'pt-BRtre': 'entre',
    'contpt-BRte': 'contente',
    'pt-BRtender': 'entender',
    'mompt-BRto': 'momento',
    'evpt-BRodd': 'evenodd',
}

for bad, good in fixes.items():
    content = content.replace(bad, good)

# Image change
content = content.replace('https://impact.pm/assets/img/new_landing/personagem_azul.png', 'https://impact.pm/assets/img/new_landing/personagem2_azul.png')

# Logo change
content = content.replace('<img src="images/logo.svg" alt="Spurdo" width="87" height="29">', '<img src="https://impact.pm/assets/img/logo.png" alt="Logo" style="height: 32px; width: auto;">')
content = content.replace('.logo img { width: 87px; height: 29px; }', '.logo img { height: 32px; width: auto; }')

# Header Links and Buttons change
old_nav = """      <nav>
        <ul>
          <li><a href="/blog">Blog</a><span class="sep">•</span></li>
          <li><a href="/marketplace/view">Mercado</a><span class="sep">•</span></li>
        </ul>
      </nav>
    </div>
    <div class="lang-btns">
      <button class="lang-btn">RU</button>
      <button class="lang-btn">UA</button>
      <button class="lang-btn">EN</button>
      <button class="lang-btn">CN</button>
    </div>"""

new_nav = """      <nav>
        <ul>
          <li><a href="/produtos">Produtos</a><span class="sep">•</span></li>
          <li><a href="/forum">Fórum</a><span class="sep">•</span></li>
          <li><a href="/suporte">Suporte</a></li>
        </ul>
      </nav>
    </div>
    <div class="auth-btns" style="display: flex; gap: 0.5rem;">
      <a href="/login"><button class="btn btn-dark" style="padding: 8px 16px; font-size: 0.875rem;">Login</button></a>
      <a href="/register"><button class="btn btn-blue" style="padding: 8px 16px; font-size: 0.875rem;">Register</button></a>
    </div>"""

content = content.replace(old_nav, new_nav)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixes applied.")
