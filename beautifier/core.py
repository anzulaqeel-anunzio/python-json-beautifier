# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import json

class JSONFormatter:
    @staticmethod
    def format_json(raw_text):
        try:
            data = json.loads(raw_text)
            return json.dumps(data, indent=4)
        except json.JSONDecodeError as e:
            return f"Error: Invalid JSON - {e}"

    @staticmethod
    def minify_json(raw_text):
        try:
            data = json.loads(raw_text)
            return json.dumps(data, separators=(',', ':'))
        except json.JSONDecodeError as e:
            return f"Error: Invalid JSON - {e}"

    @staticmethod
    def validate_json(raw_text):
        try:
            json.loads(raw_text)
            return True, "Valid JSON"
        except json.JSONDecodeError as e:
            return False, str(e)

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
