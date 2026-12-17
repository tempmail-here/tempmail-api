"""Validate the reviewed specification, examples and optional public snapshot."""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from openapi_spec_validator import validate


def load(name):
    return json.loads(Path(name).read_text())


spec = load("openapi.json")
validate(spec)
cases = load("fixtures.json")
for route, resource in spec["paths"].items():
    for method, op in resource.items():
        if method == "parameters":
            continue
        case = cases.pop(op["operationId"])
        assert case["method"] == method.upper()
        path = route.format(
            **{p["name"]: p["example"] for p in resource.get("parameters", [])}
        )
        assert case["path"] == path
        if "requestBody" in op:
            body = op["requestBody"]["content"]["application/json"]
            assert body["example"] == case["body"]
            Draft202012Validator(body["schema"]).validate(case["body"])
        assert str(case["status"]) in op["responses"]
        for status, response in op["responses"].items():
            for mime, media in response.get("content", {}).items():
                Draft202012Validator(
                    media["schema"], format_checker=FormatChecker()
                ).validate(media["example"])
                if status.startswith("2"):
                    assert int(status) == case["status"]
                    assert (mime, media["example"]) == (case["type"], case["response"])
assert not cases


def wire(obj):
    if isinstance(obj, list):
        return list(map(wire, obj))
    if isinstance(obj, dict):
        return {
            k: wire(v)
            for k, v in obj.items()
            if k
            not in {
                "description",
                "example",
                "operationId",
                "Content-Disposition",
                "WWW-Authenticate",
                "Allow",
            }
        }
    return obj


if len(sys.argv) > 1:
    assert wire(spec) == wire(load(sys.argv[1])), (
        "Review public API drift and all clients"
    )

for name in ("listInboxes", "listMessages"):
    page = load("fixtures.json")[name]["response"]
    assert len(page["items"]) <= 25
    if page["next"] is not None:
        assert len(page["items"]) == 25 and page["items"][-1]["id"] == page["next"]
