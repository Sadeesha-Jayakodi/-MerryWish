import unicodedata

TEMPLATES = {"evergreen": "Evergreen", "snowfall": "Snowfall", "golden_glow": "Golden Glow"}
FIELDS = {"recipient_name": (40, "the recipient's name"), "sender_name": (40, "your name"),
          "message": (300, "a message")}

def validate(data):
    clean, errors = {}, {}
    for key, (limit, label) in FIELDS.items():
        value = data.get(key)
        value = value if isinstance(value, str) else ""
        value = unicodedata.normalize("NFC", value.replace("\r\n", "\n")).strip()
        if not value:
            errors[key] = f"Enter {label}."
        elif len(value) > limit:
            errors[key] = f"Use {limit} characters or fewer."
        elif "\x00" in value or any(0xD800 <= ord(c) <= 0xDFFF for c in value):
            errors[key] = "Remove the unsupported characters."
        elif key == "message" and value.count("\n") > 7:
            errors[key] = "Use 8 lines or fewer."
        clean[key] = value
    template = data.get("template_key")
    if not isinstance(template, str) or template not in TEMPLATES:
        errors["template_key"] = "Choose a card design."
    clean["template_key"] = template
    return clean, errors
