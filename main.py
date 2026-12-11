import os

# The entry: one brutally honest "Restart Required to Install Updates"
# popup, spoken in the first person by the popup itself. The user opened
# their 40th tab to Google how to save all 40 tabs -- and never clicked it.
# The popup closes all 40 now, starting with the one tab that could have
# saved them.
LINE = "Restart required. You opened tab 40 to Google 'how to save all tabs' — and never clicked it. I'm closing all 40 now, starting with the one that could have saved them."


def main():
    # The house gate: entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space. Refuse to write anything outside the gate.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
