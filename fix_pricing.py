import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the first pricing section entirely
pricing_html = """<!-- PRICING -->
<section class="section">
  <div class="container">
    <p class="section-title">Planos de Assinatura</p>
    <p class="section-sub">Escolha o plano perfeito para o seu estilo de jogo</p>
    
    <div style="display: flex; gap: 1rem; margin-top: 3rem; flex-wrap: wrap; justify-content: center;">
      
      <!-- Inventory Changer -->
      <div class="dark-price-card" style="flex: 1 1 250px; max-width: 300px;">
        <div class="price-card-inner">
          <p class="price-name" style="font-size: 1.125rem; font-weight: 500;">Inventory Changer</p>
          <p class="price-desc" style="margin-top: 4px;">Focado apenas nas skins</p>
          <ul class="price-features" style="color: #fff; margin-top: 20px;">
            <li>Modificador de Inventário</li>
            <li class="blurred">Visuais / Wallhack</li>
            <li class="blurred">Aimbot Legítimo</li>
          </ul>
        </div>
        <div class="price-amount" style="color: #fff; padding: 12px; font-size: 32px; font-weight: 500;">$2 <span style="font-size: 1rem; font-weight: 300; color: rgba(255,255,255,0.6);">/ 14 dias</span></div>
        <a href="/profile"><button class="btn btn-dark btn-full">Selecionar</button></a>
      </div>

      <!-- Wall + Changer -->
      <div class="dark-price-card featured-blue" style="flex: 1 1 250px; max-width: 300px; border-color: rgb(59,130,246);">
        <span class="price-badge blue" style="position: absolute; top: -12px; left: 50%; transform: translateX(-50%); padding: 4px 12px; border-radius: 9999px; font-size: 0.75rem; font-weight: 500; color: #fff; background: rgb(59,130,246);">Mais popular</span>
        <div class="price-card-inner">
          <p class="price-name" style="font-size: 1.125rem; font-weight: 500;">Wall + Changer</p>
          <p class="price-desc" style="margin-top: 4px;">O plano mais equilibrado</p>
          <ul class="price-features" style="color: #fff; margin-top: 20px;">
            <li>Modificador de Inventário</li>
            <li>Visuais / Wallhack</li>
            <li class="blurred">Aimbot Legítimo</li>
          </ul>
        </div>
        <div class="price-amount" style="color: #fff; padding: 12px; font-size: 32px; font-weight: 500;">$3 <span style="font-size: 1rem; font-weight: 300; color: rgba(255,255,255,0.6);">/ 30 dias</span></div>
        <a href="/profile"><button class="btn btn-blue btn-full">Selecionar</button></a>
      </div>

      <!-- Wall + Aim -->
      <div class="dark-price-card" style="flex: 1 1 250px; max-width: 300px;">
        <div class="price-card-inner">
          <p class="price-name" style="font-size: 1.125rem; font-weight: 500;">Wall + Aim</p>
          <p class="price-desc" style="margin-top: 4px;">Vantagem competitiva</p>
          <ul class="price-features" style="color: #fff; margin-top: 20px;">
            <li class="blurred">Modificador de Inventário</li>
            <li>Visuais / Wallhack</li>
            <li>Aimbot Legítimo</li>
          </ul>
        </div>
        <div class="price-amount" style="color: #fff; padding: 12px; font-size: 32px; font-weight: 500;">$5 <span style="font-size: 1rem; font-weight: 300; color: rgba(255,255,255,0.6);">/ 30 dias</span></div>
        <a href="/profile"><button class="btn btn-dark btn-full">Selecionar</button></a>
      </div>

      <!-- Premium -->
      <div class="dark-price-card featured-blue" style="flex: 1 1 250px; max-width: 300px; border-color: rgb(59,130,246);">
        <span class="price-badge blue" style="position: absolute; top: -12px; left: 50%; transform: translateX(-50%); padding: 4px 12px; border-radius: 9999px; font-size: 0.75rem; font-weight: 500; color: #fff; background: rgb(59,130,246);">Máxima economia</span>
        <div class="price-card-inner">
          <p class="price-name" style="font-size: 1.125rem; font-weight: 500;">Premium (todas as funções)</p>
          <p class="price-desc" style="margin-top: 4px;">Acesso total VIP</p>
          <ul class="price-features" style="color: #fff; margin-top: 20px;">
            <li>Modificador de Inventário</li>
            <li>Visuais / Wallhack</li>
            <li>Aimbot Legítimo</li>
            <li>Todos os recursos VIP</li>
          </ul>
        </div>
        <div class="price-amount" style="color: #fff; padding: 12px; font-size: 32px; font-weight: 500;">$15 <span style="font-size: 1rem; font-weight: 300; color: rgba(255,255,255,0.6);">/ Vitalício</span></div>
        <a href="/profile"><button class="btn btn-blue btn-full">Selecionar</button></a>
      </div>

    </div>
  </div>
</section>
"""

# Replace PRICING LIGHT section
content = re.sub(r'<!-- PRICING LIGHT -->.*?<!-- DARK SECTION -->', pricing_html + '\n<!-- DARK SECTION -->', content, flags=re.DOTALL)

# Remove the duplicate Dark Pricing section inside the dark section
content = re.sub(r'<!-- Dark Pricing -->.*?<!-- FAQ -->', '<!-- FAQ -->', content, flags=re.DOTALL)

# Fix remaining broken words that were in the screenshot just in case
content = content.replace('Invpt-BRtário', 'Inventário')
content = content.replace('subscription plan', 'plano de assinatura')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Pricing section updated.")
