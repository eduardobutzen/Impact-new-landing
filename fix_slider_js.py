import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace everything from "// Image Comparison Slider & Tabs" down to "<script>" or "// FAQ toggle"
old_js_regex = r'// Image Comparison Slider & Tabs.*?// FAQ toggle'

new_js = """// Image Comparison Slider & Tabs
const container = document.getElementById('imageComparison');
const tabs = document.querySelectorAll('.tab');
const imgBefore = document.getElementById('imgBefore');
const imgAfter = document.getElementById('imgAfter');
const overlayImg = document.getElementById('imgAfterWrapper');
const dividerHandle = document.getElementById('comparisonHandle');

if (container && overlayImg && dividerHandle) {
  let isDragging = false;

  container.addEventListener('mousedown', () => isDragging = true);
  document.addEventListener('mouseup', () => isDragging = false);
  document.addEventListener('mousemove', (e) => {
    if (!isDragging) return;
    const rect = container.getBoundingClientRect();
    let pct = (e.clientX - rect.left) / rect.width * 100;
    pct = Math.min(Math.max(pct, 0), 100);
    overlayImg.style.clipPath = `inset(0 ${100 - pct}% 0 0)`;
    dividerHandle.style.left = pct + '%';
  });

  container.addEventListener('touchmove', (e) => {
    e.preventDefault();
    const rect = container.getBoundingClientRect();
    let pct = (e.touches[0].clientX - rect.left) / rect.width * 100;
    pct = Math.min(Math.max(pct, 0), 100);
    overlayImg.style.clipPath = `inset(0 ${100 - pct}% 0 0)`;
    dividerHandle.style.left = pct + '%';
  }, { passive: false });
}

if (tabs.length) {
  tabs.forEach(tab => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      imgBefore.src = tab.dataset.before;
      imgAfter.src = tab.dataset.after;
      if (overlayImg && dividerHandle) {
        overlayImg.style.clipPath = `inset(0 50% 0 0)`;
        dividerHandle.style.left = '50%';
      }
    });
  });
}

// FAQ toggle"""

content = re.sub(old_js_regex, new_js, content, flags=re.DOTALL)

# Clean up any stray "});" that might have been left over before "// FAQ toggle"
content = re.sub(r'\}\);\s*// FAQ toggle', '// FAQ toggle', content)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("JS updated successfully.")
