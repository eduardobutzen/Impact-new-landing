import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Replace HTML structure
old_html_regex = r'<div class="compare-wrap" id="compareWrap">.*?<div class="compare-divider" id="compareDivider"></div>\s*</div>'
new_html = """
    <div class="image-comparison-container" id="imageComparison">
      <img class="img-before" id="imgBefore" src="https://placehold.co/900x500/1a1a2e/ffffff?text=Antes" alt="Antes">
      <div class="img-after-wrapper" id="imgAfterWrapper">
        <img class="img-after" id="imgAfter" src="https://placehold.co/900x500/16213e/ffffff?text=Depois" alt="Depois">
      </div>
      <div class="comparison-label label-antes">Antes</div>
      <div class="comparison-label label-depois">Depois</div>
      <div class="comparison-handle" id="comparisonHandle">
        <div class="handle-line"></div>
        <div class="handle-circle">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8l4 4-4 4"/><path d="M6 16l-4-4 4-4"/><path d="M2 12h20"/></svg>
        </div>
      </div>
    </div>
"""
content = re.sub(old_html_regex, new_html.strip(), content, flags=re.DOTALL)

content = content.replace('data-before="images/customize-before-3_1.webp" data-after="images/customize-after-3_1.webp"', 
                          'data-before="https://placehold.co/900x500/1a1a2e/ffffff?text=Antes" data-after="https://placehold.co/900x500/16213e/ffffff?text=Depois"')

# 2. Add CSS
slider_css = """
    /* SLIDER CSS */
    .image-comparison-container {
      --expose: 50%;
      position: relative;
      width: 100%;
      aspect-ratio: 16 / 9;
      border-radius: 24px;
      overflow: hidden;
      margin-top: 2rem;
      background: #1a1a1a;
      cursor: ew-resize;
      user-select: none;
      -webkit-user-select: none;
      touch-action: pan-y;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.05);
    }
    .image-comparison-container img {
      position: absolute;
      top: 0; left: 0;
      width: 100%; height: 100%;
      object-fit: cover;
      pointer-events: none;
    }
    .img-after-wrapper {
      position: absolute;
      top: 0; left: 0;
      width: 100%; height: 100%;
      clip-path: inset(0 calc(100% - var(--expose)) 0 0);
      pointer-events: none;
    }
    .comparison-label {
      position: absolute;
      bottom: 1rem;
      background: rgba(0, 0, 0, 0.6);
      color: #fff;
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 0.875rem;
      font-weight: 500;
      pointer-events: none;
      z-index: 5;
      backdrop-filter: blur(4px);
    }
    .label-antes { left: 1rem; }
    .label-depois { right: 1rem; }
    .comparison-handle {
      position: absolute;
      top: 0; bottom: 0;
      left: var(--expose);
      transform: translateX(-50%);
      pointer-events: none;
      z-index: 10;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .handle-line {
      position: absolute;
      top: 0; bottom: 0; left: 50%;
      transform: translateX(-50%);
      width: 2px;
      background: #fff;
      box-shadow: 0 0 4px rgba(0,0,0,0.5);
    }
    .handle-circle {
      position: relative;
      width: 48px; height: 48px;
      background: #fff;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 10px rgba(0,0,0,0.3);
      color: #3b82f6;
    }
    .handle-circle svg { width: 24px; height: 24px; }
    .tab.active {
      border: 2px solid #3b82f6 !important;
      padding-top: 7px !important;
      padding-bottom: 7px !important;
    }
"""
content = content.replace("</style>", slider_css + "</style>")

# 3. Replace old JS with new JS
old_js_regex = r'// Tab switcher for compare section.*?}\);'
new_js = """
// Image Comparison Slider & Tabs
const container = document.getElementById('imageComparison');
const tabs = document.querySelectorAll('.tab');
const imgBefore = document.getElementById('imgBefore');
const imgAfter = document.getElementById('imgAfter');

if (container) {
  let isDragging = false;

  function updateExpose(clientX) {
    const rect = container.getBoundingClientRect();
    let x = clientX - rect.left;
    x = Math.max(0, Math.min(x, rect.width));
    const percentage = (x / rect.width) * 100;
    container.style.setProperty('--expose', `${percentage}%`);
  }

  container.addEventListener('mousedown', (e) => {
    isDragging = true;
    updateExpose(e.clientX);
  });
  window.addEventListener('mousemove', (e) => {
    if(!isDragging) return;
    updateExpose(e.clientX);
  });
  window.addEventListener('mouseup', () => {
    isDragging = false;
  });

  container.addEventListener('touchstart', (e) => {
    isDragging = true;
    updateExpose(e.touches[0].clientX);
  }, {passive: false});
  
  window.addEventListener('touchmove', (e) => {
    if(!isDragging) return;
    if (e.target.closest('#imageComparison')) {
      e.preventDefault();
    }
    updateExpose(e.touches[0].clientX);
  }, {passive: false});
  
  window.addEventListener('touchend', () => {
    isDragging = false;
  });
}

if (tabs.length) {
  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      imgBefore.src = tab.dataset.before;
      imgAfter.src = tab.dataset.after;
      if (container) container.style.setProperty('--expose', '50%');
    });
  });
}
"""
content = re.sub(old_js_regex, new_js.strip(), content, flags=re.DOTALL)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Slider successfully injected.")
