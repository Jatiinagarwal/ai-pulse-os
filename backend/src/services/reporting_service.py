def markdown_to_plain(md: str) -> str:
    return md.replace("#", "").replace("*", "").strip()
