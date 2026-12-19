import os
import re
from collections import Counter

TAG = re.compile(rb"#[a-z0-9_]+")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    # bytes.lower() only folds ASCII A-Z, exactly the case rule for tags,
    # and leaves every other byte (UTF-8 sequences included) untouched.
    counts = Counter(TAG.findall(data.lower()))
    items = counts.items()
    if len(counts) > 50:
        # Only tags at or above the 50th count can make the cut; sorting
        # just those keeps the tie order exact without sorting everything.
        from heapq import nlargest

        threshold = nlargest(50, counts.values())[-1]
        items = [(tag, c) for tag, c in items if c >= threshold]
    top = sorted(items, key=lambda kv: (-kv[1], kv[0]))[:50]
    out = b"\n".join(tag + b" " + str(count).encode() for tag, count in top) + b"\n"
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
