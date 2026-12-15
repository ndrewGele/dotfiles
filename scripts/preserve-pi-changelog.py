#!/usr/bin/env python3
"""Keep Pi's local changelog fields out of the tracked settings template.

Dotdrop calls this as: preserve-pi-changelog.py <src> <dst>
<src> is the tracked template. <dst> is what dotdrop will render and install.

lastChangelogVersion and extensionChangelogVersions are rewritten by Pi on
each machine. They are stripped from the template, then copied back from the
live file when it exists so install does not wipe them and compare stays quiet.
"""

import json
import sys
from pathlib import Path

LIVE = Path.home() / ".pi/agent" / "settings.json"
KEYS = ("lastChangelogVersion", "extensionChangelogVersions")


def member_span(text, key):
    """Return [line_start, end) of a top-level-looking JSON member, or None."""
    needle = f'"{key}"'
    i = 0
    while True:
        i = text.find(needle, i)
        if i < 0:
            return None
        after = text[i + len(needle):]
        if after.lstrip().startswith(":"):
            break
        i += len(needle)
    line_start = text.rfind("\n", 0, i) + 1
    colon = text.find(":", i)
    vstart = colon + 1
    while text[vstart] in " \t\r\n":
        vstart += 1
    _value, rel = json.JSONDecoder().raw_decode(text[vstart:])
    end = vstart + rel
    k = end
    while k < len(text) and text[k] in " \t":
        k += 1
    if k < len(text) and text[k] == ",":
        end = k + 1
        if end < len(text) and text[end] == "\n":
            end += 1
    return line_start, end


def strip_keys(text):
    for key in KEYS:
        span = member_span(text, key)
        if not span:
            continue
        start, end = span
        if start > 0 and text[start - 1] == "\n":
            start -= 1
        text = text[:start] + text[end:]
    # Drop a trailing comma left on the previous member.
    close = text.rfind("}")
    if close > 0:
        i = close - 1
        while i >= 0 and text[i] in " \t\r\n":
            i -= 1
        if i >= 0 and text[i] == ",":
            text = text[:i] + text[i + 1:]
    return text


def inject_live(text, live):
    first = member_span(live, KEYS[0])
    if first:
        snippet = live[first[0]:first[1]]
        if not snippet.endswith("\n"):
            snippet += "\n"
        brace = text.find("{")
        if brace >= 0:
            nl = text.find("\n", brace)
            at = nl + 1 if nl >= 0 else brace + 1
            text = text[:at] + snippet + text[at:]

    last = member_span(live, KEYS[1])
    if last:
        snippet = live[last[0]:last[1]].rstrip("\n").rstrip()
        if snippet.endswith(","):
            snippet = snippet.rstrip(",").rstrip()
        close = text.rfind("}")
        if close < 0:
            return text
        i = close - 1
        while i >= 0 and text[i] in " \t\r\n":
            i -= 1
        if i >= 0 and text[i] not in "{,":
            text = text[: i + 1] + "," + text[i + 1:]
            close += 1
        # The template already has a newline before the closing brace.
        text = text[:close] + snippet + "\n" + text[close:]
    return text


def main():
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <src> <dst>", file=sys.stderr)
        return 1
    src, dst = sys.argv[1], sys.argv[2]
    text = strip_keys(Path(src).read_text())
    if LIVE.is_file():
        text = inject_live(text, LIVE.read_text())
    Path(dst).write_text(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
