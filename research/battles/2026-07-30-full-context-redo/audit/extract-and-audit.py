#!/usr/bin/env python3
"""Extract accepted final responses from heterogeneous raw CLI logs and emit an audit summary."""
from __future__ import annotations

import json
import re
from pathlib import Path

RUN = Path(__file__).resolve().parent
RAW = RUN / "raw"
FINAL = RUN / "final"
FINAL.mkdir(exist_ok=True)
EXPECTED_HASH = "dcb415b61be7689c4a7e65369b655aa445f0fd32f2547ff14db12005e7ce12e1"


def json_lines(path: Path):
    for line in path.read_text(errors="replace").splitlines():
        try:
            yield json.loads(line)
        except json.JSONDecodeError:
            continue


def extract_claude(path: Path) -> str:
    results = [x.get("result", "") for x in json_lines(path) if x.get("type") == "result"]
    return results[-1] if results else ""


def extract_codex(path: Path) -> str:
    messages = []
    for x in json_lines(path):
        if x.get("type") == "item.completed":
            item = x.get("item", {})
            if item.get("type") == "agent_message" and item.get("text"):
                messages.append(item["text"])
    return messages[-1] if messages else ""


def extract_opencode(path: Path) -> str:
    chunks = []
    for x in json_lines(path):
        if x.get("type") == "text":
            part = x.get("part", {})
            text = part.get("text")
            if text:
                chunks.append(text)
    return "\n\n".join(chunks)


def extract_text(path: Path) -> str:
    return path.read_text(errors="replace")


def inspect(name: str, raw_path: Path, extractor):
    text = extractor(raw_path)
    (FINAL / f"{name}.md").write_text(text.rstrip() + "\n")
    headings = sorted(set(re.findall(r"(?m)^#{1,4}\s+([A-J])(?:[. :—-]|$)", text)))
    urls = sorted(set(re.findall(r"https?://[^\s)\]>\"']+", text)))
    file_refs = sorted(set(re.findall(r"(?:README\.md|papers/[^\s`:),]+|research/[^\s`:),]+)(?::\d+(?:[-–]\d+)?)?", text)))
    return {
        "agent": name,
        "raw_file": raw_path.name,
        "raw_bytes": raw_path.stat().st_size,
        "final_bytes": len(text.encode()),
        "context_hash_present": EXPECTED_HASH in text,
        "required_headings_found": headings,
        "required_headings_count": len(headings),
        "urls_count": len(urls),
        "file_refs_count": len(file_refs),
        "placeholder_like": len(text.strip()) < 5000 or bool(re.search(r"(?i)I (?:will|can) (?:now )?(?:prepare|provide|produce).{0,80}$", text.strip())),
    }


def main():
    specs = {
        "claude": (RAW / "claude.attempt1.stdout.jsonl", extract_claude),
        "codex": (RAW / "codex.attempt1.stdout.jsonl", extract_codex),
        "grok": (RAW / "grok.attempt2.stdout.log", extract_text),
        "opencode": (RAW / "opencode.attempt2.stdout.jsonl", extract_opencode),
        "antigravity": (RAW / "antigravity.attempt2.stdout.log", extract_text),
    }
    report = []
    for name, (path, extractor) in specs.items():
        if path.exists():
            report.append(inspect(name, path, extractor))
    (RUN / "output-audit.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
