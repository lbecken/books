"""Typeset a piem as HTML: each word over its letter count, checked against the digits of pi.
usage: python3 piem.py "text" [--fr]   (French: j' counts as a one-letter word)"""
import re, sys
from pathlib import Path
DIG = "3" + (Path(__file__).resolve().parents[1] / "data" / "pi-digits.txt").read_text().strip()
def piem(text, fr=False, big=False):
    words = re.findall(r"[A-Za-zÀ-ÿπ]+'?" if fr else r"[A-Za-zÀ-ÿπ'’]+", text)
    out, digs = [], ""
    for w in words:
        n = len(w.rstrip("'")) if fr else len(w.replace("'", "").replace("’", ""))
        digs += str(n % 10)
        out.append(f'<span class="pw">{w}<b>{n % 10}</b></span>')
    assert digs == DIG[:len(digs)], (digs, DIG[:len(digs)])
    return f'<div class="piem{" big" if big else ""}">' + "".join(out) + "</div>", len(digs)
if __name__ == "__main__":
    html, n = piem(sys.argv[1], fr="--fr" in sys.argv, big="--big" in sys.argv)
    print(html); print(n, "digits", file=sys.stderr)
