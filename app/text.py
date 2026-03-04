def normalize_whitespace(s: str) -> str:
    # BUG 3: fails when s is None, and doesn't trim correctly in some cases
    return " ".join(s.split(" "))
