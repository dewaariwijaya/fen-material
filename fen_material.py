# fen_material.py — one job, zero dependencies: score material from a FEN.
# A wanted tiny project starts like this, not as a framework.
VALUES = {"p": 1, "n": 3, "b": 3, "r": 5, "q": 9, "k": 0}

def material(fen):
    """Return (white_score, black_score) for the piece-placement field."""
    score = {"w": 0, "b": 0}
    for ch in fen.split()[0]:  # only the board part, before spaces
        if ch.isalpha():
            side = "w" if ch.isupper() else "b"
            score[side] += VALUES[ch.lower()]
    return score["w"], score["b"]

def verdict(fen):
    w, b = material(fen)
    diff = w - b
    if diff > 0:
        return f"White is up {diff} point(s): {w}-{b}"
    if diff < 0:
        return f"Black is up {-diff} point(s): {w}-{b}"
    return f"Material equal: {w}-{b}"

# Quick self-checks — run this file and they must pass silently.
assert material("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1") == (39, 39)
assert material("4k3/8/8/8/8/8/8/4K2R w K - 0 1") == (5, 0)

print(verdict("rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 1"))
print(verdict("rnb1kbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 1"))
