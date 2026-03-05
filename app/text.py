def normalize_whitespace(s: str) -> str:
    # BUG 3: fails when s is None, and doesn't trim correctly in some cases
    if s is None:
        raise TypeError("input cannot be None")
    return " ".join(s.split())
