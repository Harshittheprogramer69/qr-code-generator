import re

def is_url(text):
    pattern = re.compile(
        r'^(https?://)?([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$'
    )

    return bool(pattern.match(text))

def sanitize_filename(text):
    return re.sub(r"[^a-zA-Z0-9_-]","_",text)[:30]