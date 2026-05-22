import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add CSS for header.dark-mode
header_dark_css = """
    /* ESTILO DO CABEÇALHO QUANDO ESTÁ NA SEÇÃO ESCURA */
    header {
      transition: background 0.3s ease, box-shadow 0.3s ease;
    }
    header.dark-mode {
      background: rgba(15, 15, 15, 0.6) !important;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.5) !important;
      border-bottom: 1px solid rgba(255,255,255,0.06) !important;
    }
    header.dark-mode .header-inner a, header.dark-mode .header-inner span.sep {
      color: rgba(255, 255, 255, 0.6) !important;
    }
    header.dark-mode .header-inner a:hover {
      color: #ffffff !important;
    }
    header.header-inner a, header .header-inner span.sep {
      transition: color 0.3s ease;
    }
"""
content = content.replace("</style>", header_dark_css + "</style>")

# Add JS script before </body>
js_script = """
<!-- SCRIPT DE TRANSIÇÃO DO CABEÇALHO -->
<script>
  document.addEventListener('scroll', function() {
    const darkSection = document.querySelector('.dark-divider'); // Use divider as the threshold
    const header = document.querySelector('header');
    if (darkSection && header) {
      const rect = darkSection.getBoundingClientRect();
      // When the top of the dark divider hits the bottom of the header
      if (rect.top <= header.offsetHeight) {
        header.classList.add('dark-mode');
      } else {
        header.classList.remove('dark-mode');
      }
    }
  });
</script>
</body>
"""
content = content.replace("</body>", js_script)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Header JS transition applied.")
