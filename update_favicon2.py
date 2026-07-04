import os
import re

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # The previous replacement left garbage. Let's find it.
        # It looks like: <link rel="icon" type="image/png" href="favicon.png"><text y=%22.9em%22 font-size=%2290%22>??</text></svg>">
        # or similar. Let's just find <link rel="icon"[^>]*> and anything after it up to </svg>">
        # Actually, let's just restore from git and do it properly.
