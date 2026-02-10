def markdown_to_blocks(markdown):
    markdown = markdown.strip()  

    # split into lines first
    lines = markdown.split("\n")
    normalized_lines = []

    for line in lines:
        if line.strip() == "":
            # treat any whitespace-only line as a real blank
            normalized_lines.append("")
        else:
            normalized_lines.append(line)

    # re-join with '\n', now blank lines are truly empty
    normalized = "\n".join(normalized_lines)

    blocks = []
    for block in normalized.split("\n\n"):
        if block.strip() == "":
            continue
        block_lines = block.split("\n")
        cleaned_lines = [line.strip() for line in block_lines]
        cleaned_block = "\n".join(cleaned_lines)

        blocks.append(cleaned_block)
    return blocks