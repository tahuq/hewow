"""Interp vars checks for INI and config files (python, single file, no dependencies)"""
import sys
import re


NAME = "hewow"


REF = re.compile(r"%\((\w+)\)s|\$\{(\w+)\}")


def scan(items, everything):
    keys = set()
    for _, text in everything:
        stripped = text.strip()
        if "=" in stripped and not stripped.startswith(("#", ";", "[")):
            keys.add(stripped.split("=", 1)[0].strip().lower())
    out = []
    for no, text in items:
        stripped = text.strip()
        if "=" not in stripped or stripped.startswith(("#", ";", "[")):
            continue
        value = stripped.split("=", 1)[1]
        for m in REF.finditer(value):
            name = m.group(1) or m.group(2)
            if name.lower() not in keys:
                out.append((no, "interpolation refers to undefined key '%s'" % name))
    return out


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def parse_items(text):
    return [(no, line) for no, line in enumerate(text.splitlines(), 1) if line.strip()]


def run(args: list[str]) -> int:
    paths = []
    use_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "--from-stdin":
            use_stdin = True
        elif arg == "-" or not arg.startswith("--"):
            paths.append(arg)
        else:
            print(NAME + ": unsupported option " + arg, file=sys.stderr)
            return 2
        i += 1
    if use_stdin:
        paths.append("-")
    if not paths:
        print("usage: python -m %s [options] FILE..." % NAME, file=sys.stderr)
        return 2
    findings = []
    for path in paths:
        try:
            text = read_source(path)
        except (OSError, UnicodeDecodeError) as exc:
            print("%s: cannot read %s: %s" % (NAME, path, exc), file=sys.stderr)
            return 2
        src = "<stdin>" if path == "-" else path
        everything = parse_items(text)
        items = everything
        findings.extend((src, no, msg) for no, msg in sorted(scan(items, everything)))
    for src, no, msg in findings:
        print(f"{src}:{no}: hewow: {msg}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
