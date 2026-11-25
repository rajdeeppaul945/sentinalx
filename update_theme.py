import os
import re

files = [
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\dashboard.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\logs.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\alerts.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\incidents.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\devices.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\users.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\rules.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\mitre.html",
    r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx\templates\reports.html"
]

def update_class(m):
    cls_str = m.group(1)
    
    cls_str = cls_str.replace('text-white-50', 'text-muted')
    cls_str = re.sub(r'\btable-dark\b', '', cls_str)
    cls_str = re.sub(r'\btext-light\b', '', cls_str)
    
    if 'badge-severity' not in cls_str and 'badge-status' not in cls_str:
        cls_str = re.sub(r'\btext-white\b', '', cls_str)
        
    if 'btn' in cls_str or 'bg-' in cls_str:
        cls_str = re.sub(r'\btext-dark\b', '', cls_str)
        
    cls_str = cls_str.replace('btn-outline-cyan', 'btn-outline-primary')
    cls_str = cls_str.replace('btn-close-white', '')
    
    # Clean spaces
    cls_str = " ".join(cls_str.split())
    
    return f'class="{cls_str}"'

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    content = re.sub(r'class="([^"]*)"', update_class, content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Done updating files.")
