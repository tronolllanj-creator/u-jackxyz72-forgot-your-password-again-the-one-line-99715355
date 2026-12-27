# grader entrypoint
import os
import sys

TEXT = "My cat walked across the keyboard during the reset and now my password secretly includes her headbutt."

def main():
    # determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    
    # validate length and non-empty stripped content
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content validation failed")
    
    # create target directory
    os.makedirs(out_dir, exist_ok=True)
    target_path = os.path.join(out_dir, "entry.txt")
    
    # write content as UTF-8
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # print output path and character count
    print(f"{target_path} {len(content)}")

if __name__ == "__main__":
    main()
