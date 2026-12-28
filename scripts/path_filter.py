import re


def items(value):
    value = value.strip()
    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value if re.fullmatch(r"[A-Za-z0-9_./-]+", value) else None


def push_filter(text):
    lines = [line for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    try:
        start = lines.index("on:") + 1
    except ValueError:
        return None
    inside, key, found, step = False, "", {}, 0
    for line in lines[start:]:
        indent = len(line) - len(line.lstrip(" "))
        if not indent:
            break
        step = step or indent
        word = line.strip()
        if indent == step:
            inside, key = word == "push:", ""
            if word.startswith("push:") and not inside:
                return None
        elif inside and word.startswith("-") and key:
            value = items(word[1:])
            if value is None:
                return None
            found[key].append(value)
        elif inside:
            name, _, rest = word.partition(":")
            key = name if name in ("paths", "paths-ignore") else ""
            if key:
                if rest.strip():
                    return None
                found[key] = []
    if len(found) != 1:
        return None
    key, patterns = next(iter(found.items()))
    if not patterns or any(c in p for p in patterns for c in "?+[]\\{}"):
        return None
    if key == "paths-ignore" and any(p.startswith("!") for p in patterns):
        return None
    return key, patterns


def matches(pattern, name):
    parts = re.split(r"(\*\*/|\*\*|\*)", pattern)
    wild = {"**/": "(?:.*/)?", "**": ".*", "*": "[^/]*"}
    return re.fullmatch("".join(wild.get(part, re.escape(part)) for part in parts), name) is not None


def ignores_all(rule, names):
    key, patterns = rule
    for name in names:
        if key == "paths-ignore":
            if not any(matches(p, name) for p in patterns):
                return False
            continue
        wanted = False
        for pattern in patterns:
            if matches(pattern.removeprefix("!"), name):
                wanted = not pattern.startswith("!")
        if wanted:
            return False
    return True
