import re

def is_url(text):
    return text.startswith('http://') or text.startswith('https://')

def sanitize_filename(text):
    return re.sub(r"[^a-zA-Z0-9_-]","_",text)[:30]