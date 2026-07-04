import os
import re

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        content = re.sub(r'<link rel="icon"\s*href="data:image/svg\+xml,.*?</svg>">', '<link rel="icon" type="image/png" href="favicon.png">', content, flags=re.DOTALL)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
