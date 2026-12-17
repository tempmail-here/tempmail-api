"""Report affected SDK methods for an API review."""

import json
import re
import sys
from pathlib import Path


def operations(spec):
    for route, methods in spec["paths"].items():
        for method, op in methods.items():
            if method != "parameters":
                yield op["operationId"], (method, route, methods.get("parameters"), op)


base, current = [json.loads(Path(name).read_text()) for name in sys.argv[1:]]
old, new = (dict(operations(spec)) for spec in (base, current))
shared = any(
    base.get(k) != current.get(k) for k in ("servers", "components", "security")
)
print("## Client review")
for name in sorted(old.keys() | new.keys()):
    if shared or old.get(name) != new.get(name):
        python = re.sub("[A-Z]", lambda m: "_" + m[0].lower(), name)
        go = name[:1].upper() + name[1:]
        print(
            f"- Python and Rust `{python}`, Node, PHP and Java `{name}`, "
            f"Go `{go}`, .NET `{go}Async`"
        )
        if name == "listMessages":
            print("- Also check all polling helpers and the pagination examples")
print(
    "Review cost, expiry, scopes and rate policy manually even for documentation-only changes."
)
