SEPARATOR = "=" * 40
AUTHOR_LABELS = {"uk": "Автор", "en": "Author", "de": "Autor"}
DEFAULT_LANG = "en"
LARGE_LIMIT = 1000
MEDIUM_LIMIT = 100


def _header(title, author, lang):
    label = AUTHOR_LABELS.get(lang, AUTHOR_LABELS[DEFAULT_LANG])
    return [SEPARATOR, f"REPORT: {title}", f"{label}: {author}"]


def _size(value):
    if value > LARGE_LIMIT:
        return "large"
    if value > MEDIUM_LIMIT:
        return "medium"
    return "small"


def _format_item(item):
    kind = item["type"].capitalize()
    if kind not in ("Income", "Expense", "Tax"):
        return f"Unknown: {item['value']}"
    return f"{kind} ({_size(item['value'])}): {item['value']}"


def _total(items):
    total = 0
    for item in items:
        if item["type"] == "income":
            total += item["value"]
        elif item["type"] == "expense":
            total -= item["value"]
    return total


def build_report(title, items, author, footer, lang="en"):
    lines = _header(title, author, lang)
    lines.extend(_format_item(item) for item in items)
    lines.append(f"Total: {_total(items)}")
    lines.append(SEPARATOR)
    lines.append(footer)
    return "\n".join(lines)