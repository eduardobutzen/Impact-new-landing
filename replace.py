import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Swap main background and text
content = content.replace('background: #fff; color: #0f0f0f;', 'background: #0f0f0f; color: #fff;')
# Header
content = content.replace('background: rgba(255,255,255,0.8);', 'background: rgba(15,15,15,0.8);')
content = content.replace('border-bottom: 1px solid rgba(0,0,0,0.06);', 'border-bottom: 1px solid rgba(255,255,255,0.06);')
# General text colors
content = content.replace('color: #0f0f0f;', 'color: #fff;')
content = content.replace('rgba(15,15,15,0.6)', 'rgba(255,255,255,0.6)')
content = content.replace('rgba(15,15,15,0.2)', 'rgba(255,255,255,0.2)')
content = content.replace('rgba(0,0,0,0.15)', 'rgba(255,255,255,0.15)')
content = content.replace('rgba(0,0,0,0.06)', 'rgba(255,255,255,0.06)')
content = content.replace('rgba(15,15,15,0.04)', 'rgba(255,255,255,0.04)')
content = content.replace('rgba(15,15,15,0.3)', 'rgba(255,255,255,0.3)')

# Cards backgrounds
content = content.replace('background: #f2f2f2;', 'background: #1a1a1a;')
content = content.replace('background: #e5e7eb;', 'background: #1a1a1a;')
content = content.replace('background: #ebebeb;', 'background: #242424;')
content = content.replace('background: #f5f5f5;', 'background: #1a1a1a;')

# Orange to Blue
content = content.replace('#E5733F', '#3F87E5')
content = content.replace('#e5733f', '#3F87E5')
content = content.replace('229,115,63', '63,135,229')
content = content.replace('btn-orange', 'btn-blue')
content = content.replace('rgb(251,146,60)', 'rgb(59,130,246)')
content = content.replace('rgb(255,247,237)', 'rgb(30,58,138)') # dark blue bg for featured
content = content.replace('rgb(249,115,22)', 'rgb(59,130,246)')
content = content.replace('featured-orange', 'featured-blue')
content = content.replace('care-block orange', 'care-block blue')
content = content.replace('.care-block.orange', '.care-block.blue')
content = content.replace('badge orange', 'badge blue')
content = content.replace('.price-badge.orange', '.price-badge.blue')
content = content.replace('.tab.active { background: #fff;', '.tab.active { background: #3F87E5;')

# SVG icons color in care-block
content = content.replace('.care-block svg { width: 32px; height: 32px; color: #0f0f0f; }', '.care-block svg { width: 32px; height: 32px; color: #fff; }')

# Divider in dark mode (now it's all dark mode, so maybe we don't need the divider, but let's change its color)
content = content.replace('border-bottom: 40px solid #0F0F0F;', 'border-bottom: 40px solid #1a1a1a;')

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Replacement complete.")
