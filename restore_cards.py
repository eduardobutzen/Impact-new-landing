import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

missing_cards = """
      <div class="care-block">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" style="width: 32px; height: 32px;">
          <path fill-rule="evenodd" d="M3 6a3 3 0 013-3h12a3 3 0 013 3v12a3 3 0 01-3 3H6a3 3 0 01-3-3V6zm3-1.5a1.5 1.5 0 00-1.5 1.5v12a1.5 1.5 0 001.5 1.5h4.5V4.5H6zm7.5 0v15h4.5a1.5 1.5 0 001.5-1.5V6a1.5 1.5 0 00-1.5-1.5h-4.5z" clip-rule="evenodd" />
        </svg>
        <h3>Interface amigável</h3>
        <p>Uma interface bonita e bem projetada para a sua conveniência</p>
      </div>
      <div class="care-block">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" style="width: 32px; height: 32px;">
          <path fill-rule="evenodd" d="M12.516 2.17a.75.75 0 00-1.032 0 11.209 11.209 0 01-7.877 3.08.75.75 0 00-.722.515A12.74 12.74 0 002.25 9.75c0 5.942 4.064 10.933 9.563 12.348a.749.749 0 00.374 0c5.499-1.415 9.563-6.406 9.563-12.348 0-1.39-.223-2.73-.635-3.985a.75.75 0 00-.722-.516l-.143.001c-2.996 0-5.717-1.17-7.734-3.08zm3.094 8.016a.75.75 0 10-1.22-.872l-3.236 4.53L9.53 12.22a.75.75 0 00-1.06 1.06l2.25 2.25a.75.75 0 001.14-.094l3.75-5.25z" clip-rule="evenodd" />
        </svg>
        <h3>Foco em segurança</h3>
        <p>Tecnologia de proteção de ponta para minimizar o risco de banimentos</p>
      </div>"""

content = content.replace('<div class="care-grid">', '<div class="care-grid">' + missing_cards)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Cards restored.")
