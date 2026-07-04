import os
import re

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        content = re.sub(r'<<<<<<< HEAD=======<<<<<<< HEAD>>>>>>> 3d645afc384ee5c6562843106598c5691b9f1393\r?\n?', '', content)
        content = re.sub(r'<<<<<<< HEAD=======>>>>>>> 3d645afc384ee5c6562843106598c5691b9f1393\r?\n?', '', content)
        content = re.sub(r'<<<<<<< HEAD=======<<<<<<< HEAD>>>>>>>.*?\r?\n?', '', content) # generic fallback
        
        idx = content.find('</html>')
        if idx >= 0:
            content = content[:idx + 7] + '\n'

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
