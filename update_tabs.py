import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_tab_regex = r'<div class="tab-bar" id="tabBar">.*?</div>'
new_tab_html = """
    <div class="tab-bar" id="tabBar" style="justify-content: center;">
      <button class="tab active" data-before="https://impact.pm/assets/img/new_landing/mask2.png?v=1779475493" data-after="https://impact.pm/assets/img/new_landing/mask1.png?v=1779475493">Wallhack bonito e personalizado</button>
      <button class="tab" data-before="images/customize-before-1_1.webp" data-after="images/customize-after-1_1.webp">Personalização de mapa</button>
      <button class="tab" data-before="images/customize-before-2_1.webp" data-after="images/customize-after-2_1.webp">Inventory changer</button>
      <button class="tab" data-before="https://placehold.co/900x500/1a1a2e/ffffff?text=Granade+Helper+Antes" data-after="https://placehold.co/900x500/16213e/ffffff?text=Granade+Helper+Depois">Granade Helper</button>
    </div>
""".strip()

content = re.sub(old_tab_regex, new_tab_html, content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Tabs updated and centered.")
