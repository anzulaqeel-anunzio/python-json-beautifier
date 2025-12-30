# JSON Beautifier & Minifier CLI

A simple tool to format (pretty-print) or minify JSON text. It also serves as a quick validator.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Pretty Print**: Styles JSON with 4-space indentation for readability.
*   **Minify**: Removes unnecessary whitespace to save space.
*   **Validate**: Quickly checks if your JSON syntax is correct.
*   **Pipe Support**: Can read from stdin (use `-` as filename).

## Usage

```bash
python run_beautifier.py [file] [options]
```

### Arguments

*   `file`: The JSON file path, or `-` to read from piped input.
*   `--minify`, `-m`: Minify the output.
*   `--validate`, `-v`: Check validity only.
*   `--output`, `-o`: Save result to a file.

### Examples

**1. Beautify a File**
```bash
python run_beautifier.py data.json
```

**2. Minify and Save**
```bash
python run_beautifier.py big_data.json --minify --output minified.json
```

**3. Format from Clipboard (Mac/Linux)**
```bash
pbpaste | python run_beautifier.py -
```

**4. Validate**
```bash
python run_beautifier.py config.json --validate
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
