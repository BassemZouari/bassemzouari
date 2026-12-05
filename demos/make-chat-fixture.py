"""Create a fictional conversation ZIP, refusing existing output."""
import json
import sys
import zipfile
from pathlib import Path


if len(sys.argv) != 2:
    raise SystemExit("Usage: python -I make-chat-fixture.py NEW_OUTPUT.zip")

record = {
    "id": "portfolio-fixture",
    "title": "Synthetic compiler exercise",
    "create_time": 1700000000,
    "update_time": 1700000001,
    "current_node": "root",
    "mapping": {
        "root": {
            "id": "root",
            "parent": None,
            "children": [],
            "message": {
                "id": "message-fixture",
                "author": {"role": "user"},
                "create_time": 1700000000,
                "content": {
                    "content_type": "text",
                    "parts": ["A fictional compiler exercise about lexical analysis."],
                },
            },
        },
    },
}

with zipfile.ZipFile(Path(sys.argv[1]), "x", compression=zipfile.ZIP_DEFLATED) as archive:
    archive.writestr("conversations.json", json.dumps([record], ensure_ascii=False))
