"""Balanced brackets checker: one verdict per input line."""

OPEN_TO_CLOSE = {40: 41, 91: 93, 123: 125}
CLOSERS = frozenset((41, 93, 125))


def line_is_balanced(line):
    stack = []
    push = stack.append
    pop = stack.pop
    for byte in line:
        expected = OPEN_TO_CLOSE.get(byte)
        if expected is not None:
            push(expected)
        elif byte in CLOSERS:
            if not stack or pop() != byte:
                return False
    return not stack


def solve():
    import os

    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    source_name = names[0]
    with open(os.path.join(input_dir, source_name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    verdicts = [
        b"true\n" if line_is_balanced(line) else b"false\n" for line in lines
    ]
    os.makedirs(output_dir, exist_ok=True)
    target_name = source_name[:-3] + ".out"
    with open(os.path.join(output_dir, target_name), "wb") as handle:
        handle.writelines(verdicts)


if __name__ == "__main__":
    solve()
