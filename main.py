import os
import sys

LINE = "dear, made u executor of my estate. mostly tupperware and secrets. don't lose the lids. Love Grandma"

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = LINE + '\n'
    
    if not (1 <= len(content) <= 120 and content.strip()):
        raise ValueError('validation failed')
    
    out_path = out_dir + os.sep + 'entry.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    
    print(out_path, len(content))

if __name__ == '__main__':
    main()
