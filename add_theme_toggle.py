import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Inject Dark Theme Overrides CSS
dark_theme_css = """
  <style id="dark-theme-overrides">
    body.dark-theme, html.dark-theme {
      background: #0f0f0f !important;
      color: #ffffff !important;
    }
    body.dark-theme .hero-title,
    body.dark-theme .section-title,
    body.dark-theme .hero-stat-nums p,
    body.dark-theme .care-block h3,
    body.dark-theme .care-block strong {
      color: #ffffff !important;
    }
    body.dark-theme .hero-subtitle,
    body.dark-theme .section-sub,
    body.dark-theme .hero-stat-label,
    body.dark-theme .care-block p {
      color: rgba(255, 255, 255, 0.6) !important;
    }
    body.dark-theme .hero-cta {
      background: transparent !important;
      border: none !important;
      box-shadow: none !important;
    }
    body.dark-theme .care-block,
    body.dark-theme .compare-wrap,
    body.dark-theme .customize-cta {
      background: #1a1a1a !important;
      border: 1px solid rgba(255,255,255,0.06) !important;
      box-shadow: none !important;
    }
    body.dark-theme .tab-bar {
      background: #242424 !important;
      border: none !important;
      box-shadow: none !important;
    }
    body.dark-theme .tab {
      color: rgba(255, 255, 255, 0.6) !important;
    }
    body.dark-theme .tab.active {
      background: #3F87E5 !important;
      color: #fff !important;
    }
    body.dark-theme header {
      background: rgba(15, 15, 15, 0.6) !important;
      border-bottom: 1px solid rgba(255,255,255,0.06) !important;
      box-shadow: none !important;
    }
    body.dark-theme .header-inner a, body.dark-theme .header-inner span.sep {
      color: rgba(255, 255, 255, 0.6) !important;
    }
    body.dark-theme .header-inner a:hover {
      color: #ffffff !important;
    }
    body.dark-theme .lang-btn, body.dark-theme .btn-dark {
      border: 1px solid rgba(255,255,255,0.06) !important;
      background: #1a1a1a !important;
      color: #fff !important;
    }
    body.dark-theme .lang-btn:hover, body.dark-theme .btn-dark:hover {
      background: #242424 !important;
    }
  </style>
</head>
"""

content = content.replace("</head>", dark_theme_css)

# 2. Inject Toggle Button
toggle_button_html = """
<button id="themeToggle" style="
  position: fixed;
  bottom: 24px;
  right: 24px;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: #2563eb;
  color: #fff;
  border: none;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4);
  cursor: pointer;
  z-index: 9999;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.2s, background 0.2s;
" onmouseover="this.style.transform='scale(1.1)'" onmouseout="this.style.transform='scale(1)'">
  <svg id="themeIcon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
  </svg>
</button>
<script>
  const themeToggle = document.getElementById('themeToggle');
  const themeIcon = document.getElementById('themeIcon');
  
  themeToggle.addEventListener('click', () => {
    document.body.classList.toggle('dark-theme');
    document.documentElement.classList.toggle('dark-theme');
    
    if (document.body.classList.contains('dark-theme')) {
      themeIcon.innerHTML = '<circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>';
      themeToggle.style.background = '#1e293b';
      themeToggle.style.boxShadow = '0 4px 14px rgba(0,0,0,0.4)';
    } else {
      themeIcon.innerHTML = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>';
      themeToggle.style.background = '#2563eb';
      themeToggle.style.boxShadow = '0 4px 14px rgba(37, 99, 235, 0.4)';
    }
  });
</script>
</body>
"""

content = content.replace("</body>", toggle_button_html)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Toggle button injected.")
