# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from beautifier.core import JSONFormatter

def main():
    parser = argparse.ArgumentParser(description="JSON Beautifier & Minifier")
    parser.add_argument("file", help="Path to JSON file (or use '-' for stdin)")
    parser.add_argument("--minify", "-m", action="store_true", help="Minify instead of pretty-print")
    parser.add_argument("--validate", "-v", action="store_true", help="Only validate, do not output")
    parser.add_argument("--output", "-o", help="Write output to file instead of stdout")

    args = parser.parse_args()

    # Read input
    content = ""
    try:
        if args.file == '-':
            content = sys.stdin.read()
        else:
            if not os.path.exists(args.file):
                print(f"Error: File '{args.file}' not found.")
                sys.exit(1)
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
    except Exception as e:
        print(f"Error reading input: {e}")
        sys.exit(1)

    # Process
    formatter = JSONFormatter()
    
    if args.validate:
        is_valid, msg = formatter.validate_json(content)
        if is_valid:
            print("✅ Valid JSON")
            sys.exit(0)
        else:
            print(f"❌ Invalid JSON: {msg}")
            sys.exit(1)

    result = ""
    if args.minify:
        result = formatter.minify_json(content)
    else:
        result = formatter.format_json(content)

    if result.startswith("Error:"):
        print(result)
        sys.exit(1)

    # Output
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(result)
            print(f"Output written to {args.output}")
        except Exception as e:
            print(f"Error writing output: {e}")
            sys.exit(1)
    else:
        print(result)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
