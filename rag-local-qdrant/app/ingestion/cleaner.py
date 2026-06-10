import re

def clean_text(text: str) -> str:
    """
    function untuk membersihkan text basic:
    - normalize newline
    - hapus spasi berlebih
    - hapus line berlebih
    """
    
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
     
    cleaned_lines = []
    empty_count = 0
     
    for line in lines:
        if line == "":
            empty_count += 1
        if empty_count <= 1:
            cleaned_lines.append(line)
    else:
        empty_count = 0
        cleaned_lines.append(line)

    cleaned_text = "\n".join(cleaned_lines).strip()

    return cleaned_text
             