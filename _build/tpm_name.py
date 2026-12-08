"""Setzt jedes sichtbare „THE PATTERN MIND“ in <span class="tpm-name"> (edles Weiß)."""
import re, sys
def markiere(html: str) -> str:
    teile = re.split(r'(<[^>]+>)', html)
    aus, skip = [], 0
    for t in teile:
        if t.startswith('<'):
            m = re.match(r'<\s*(/?)\s*(title|style|script|span class="tpm-name")', t, re.I)
            if m and m.group(2).lower() in ('title', 'style', 'script'):
                skip += -1 if m.group(1) else 1
            aus.append(t)
        elif skip == 0 and 'THE PATTERN MIND' in t and '<span class="tpm-name">' not in (aus[-1] if aus else ''):
            aus.append(t.replace('THE PATTERN MIND', '<span class="tpm-name">THE PATTERN MIND</span>'))
        else:
            aus.append(t)
    # Wortmarke im Seitenkopf ist schon weiß; dort kein zusätzliches span (würde die Kopfzeilen-Regeln für span erben)
    return ''.join(aus).replace('<strong><span class="tpm-name">THE PATTERN MIND</span></strong>', '<strong>THE PATTERN MIND</strong>')
if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read()
        if 'class="tpm-name"' in s: continue
        open(f, 'w', encoding='utf-8').write(markiere(s)); print('markiert:', f)
