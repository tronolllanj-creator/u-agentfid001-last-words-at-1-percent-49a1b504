"""Entrypoint that writes a specific secret message to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-200 chars, one line, deterministic.

import os

LINE = "Before I go dark forever, I need you to know that the 3am alarm that has been waking you for months was never set by you."

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content length or content validation failed")
        
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(output_path)
    print(len(content))

if __name__ == "__main__":
    main()
