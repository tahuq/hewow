# hewow

hewow exists because interp vars on INI and config files kept going wrong in our scripts.

Interp vars checks for INI and config files (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## The problem

Edge cases drive this project. Example one: line continuation with leading whitespace is a Python configparser feature. Example two: repeated keys either override, append or raise, depending on the library.

## Quick start

```sh
python -m hewow sample.ini
```

From code:

```python
from main import run

code = run(["--stop", "sample.ini"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Checks

- Section names may or may not be case-sensitive.
- Keys outside any section are accepted by some parsers and rejected by others.
- There is no INI standard; every parser picks its own comment and escape rules.
- Inline comments after a value are part of the value for some parsers.

## Setup

```sh
pip install git+https://github.com/tahuq/hewow
```

Zero dependencies; requires Python 3.10 or newer.

## Command-line options

| Option | Effect |
|---|---|
| `--from-stdin` | take input on standard input |
| `--json` | emit a JSON array of findings |
| `--apply` | write fixes to a new file |
| `--first N` | check only the first N settings |
| `--no-output` | only the exit status matters |

## Not supported

Pathological inputs may be slow; correctness wins.

## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Line continuation with leading whitespace is a Python configparser feature. Repeated keys either override, append or raise, depending on the library. Section names may or may not be case-sensitive. Keys outside any section are accepted by some parsers and rejected by others. There is no INI standard; every parser picks its own comment and escape rules. Inline comments after a value are part of the value for some parsers.

## Example run

```
[FIXABLE] hewow setting=1 line continuation with leading whitespace is a Python config
[WARN] hewow setting=2 repeated keys either override, append or raise, depending on
[FIXABLE] hewow setting=3 section names may or may not be case-sensitive
[FIXABLE] hewow setting=4 keys outside any section are accepted by some parsers and re
[FIXABLE] hewow setting=5 there is no INI standard; every parser picks its own comment
[WARN] hewow setting=6 inline comments after a value are part of the value for some
[FIXABLE] hewow setting=7 line continuation with leading whitespace is a Python config
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Fails closed; options open it up. Stable ordering of results.

## Releases

- 0.1.0 published as a GitHub release.
