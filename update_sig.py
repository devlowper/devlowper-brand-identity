import sys
import re

file_path = r'e:\HTML Code Practice\logo\index.html'

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
except Exception as e:
    print(f"Error reading file: {e}")
    sys.exit(1)

idx = content.find('<span class="ac-lbl" style="color:var(--gray-400);">Email Signature</span>')
if idx == -1:
    print("Could not find Email Signature section")
    sys.exit(1)

start_idx = content.rfind('<div class="ac" style="background:#fff;">', 0, idx)
end_idx = content.find('<div class="ac" style="background:var(--dark);">', idx)
if end_idx == -1:
    print("Could not find end of section")
    end_idx = len(content)

original_block = content[start_idx:end_idx]

match = re.search(r'src="(data:image/[^;]+;base64,[^"]+)"', original_block)
if not match:
    print("Could not find base64 image")
    img_src = ""
else:
    img_src = match.group(1)

new_block = f'''<div class="ac email-sig-card" style="background: var(--dark); border: 1px solid rgba(255, 255, 255, 0.1); backdrop-filter: blur(16px); position: relative; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.15); color: #fff; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);">
    <style>
        .email-sig-card:hover {{
            transform: translateY(-4px) scale(1.02);
            box-shadow: 0 24px 48px rgba(0,0,0,0.4) !important;
            border-color: rgba(255, 255, 255, 0.2) !important;
        }}
    </style>
    
    <!-- Decorative gradient blobs -->
    <div style="position: absolute; top: -50px; right: -50px; width: 150px; height: 150px; background: var(--blue); filter: blur(60px); opacity: 0.3; z-index: 1; pointer-events: none;"></div>
    <div style="position: absolute; bottom: -50px; left: -50px; width: 120px; height: 120px; background: var(--blue-light); filter: blur(60px); opacity: 0.2; z-index: 1; pointer-events: none;"></div>

    <span class="ac-lbl" style="color:rgba(255,255,255,0.5); position: relative; z-index: 2; font-family: 'DM Mono', monospace; text-transform: uppercase; letter-spacing: 1px; font-size: 11px;">Email Signature</span>
    
    <div style="display:flex;align-items:center;gap:16px;margin-bottom:20px;padding-bottom:20px;border-bottom:1px solid rgba(255,255,255,0.1); position: relative; z-index: 2;">
        <div style="position: relative;">
            <img src="{img_src}" style="width:56px;height:56px;object-fit:cover;border-radius:50%; border: 2px solid var(--blue); padding: 3px; position:relative; z-index:2; background: var(--dark);" alt="logo" />
            <div style="position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: var(--blue); border-radius: 50%; filter: blur(10px); opacity: 0.6; z-index: 1; margin: -2px;"></div>
        </div>
        <span style="font-size:24px;font-weight:700;color:#fff; letter-spacing: -0.5px; font-family: 'Space Grotesk', sans-serif;">devlowper</span>
    </div>
    
    <div style="position: relative; z-index: 2;">
        <div style="font-weight:700;font-size:20px;color:#fff; font-family: 'Space Grotesk', sans-serif; margin-bottom: 6px;">Rakib Hossen</div>
        <div style="font-size:12px;color:var(--blue-light);font-weight:700; margin-bottom: 12px; letter-spacing: 1px; text-transform: uppercase;">Full Stack Web Developer</div>
        
        <div style="font-size:14px;color:rgba(255,255,255,0.8); display: flex; align-items: center; gap: 8px; font-family: 'DM Mono', monospace; background: rgba(255,255,255,0.05); padding: 8px 12px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.05); width: fit-content; transition: background 0.3s;">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="var(--blue-light)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>
            ahmedrakin45@gmail.com
        </div>
    </div>
</div>
'''

content = content[:start_idx] + new_block + content[end_idx:]

try:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
except Exception as e:
    print(f"Error writing file: {e}")
    sys.exit(1)

print("Updated Email Signature block successfully!")
