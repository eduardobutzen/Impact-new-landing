import re

with open('d:/projetos/impact-landing/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Replace Favicon
content = re.sub(r'<link rel="icon"[^>]+>', '<link rel="icon" type="image/png" href="https://impact.pm/forum/data/assets/logo/impact_v3_logo_loader.png">', content)

# 2. Replace Title
content = re.sub(r'<title>.*?</title>', '<title>impact.pm</title>', content)

# 3. Replace all "Spurdo" and "spurdo" to "Impact" and "impact"
content = content.replace("Spurdo", "Impact")
content = content.replace("spurdo", "impact")

# Ensure the footer logo reads impact.pm instead of impact!
content = content.replace("<span>impact</span><span>!</span>", "<span>impact</span><span>.pm</span>")

# 4. Add Title Animation JS
title_animation_script = """
<!-- SCRIPT DE ANIMAÇÃO DO TÍTULO DA ABA -->
<script>
  (function() {
    const titleText = "impact.pm";
    let frames = [];
    // Typing forward
    for(let i=1; i<=titleText.length; i++) {
        frames.push(titleText.substring(0, i));
    }
    // Pause at full text
    frames.push("impact.pm", "impact.pm", "impact.pm");
    // Deleting backward
    for(let i=titleText.length-1; i>=1; i--) {
        frames.push(titleText.substring(0, i));
    }
    // Pause at empty (or just one letter)
    frames.push("i", "i");
    
    let frameIndex = 0;
    setInterval(() => {
      document.title = frames[frameIndex] + (frameIndex % 2 === 0 ? "|" : ""); // Add a blinking cursor effect
      frameIndex = (frameIndex + 1) % frames.length;
    }, 250);
  })();
</script>
</body>
"""
content = content.replace("</body>", title_animation_script)

with open('d:/projetos/impact-landing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Title animation, favicon and branding updated.")
