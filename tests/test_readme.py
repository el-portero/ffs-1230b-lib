from pathlib import Path

import slugkit

README = Path(__file__).resolve().parent.parent / "README.md"


def test_readme_documents_every_public_name():
    text = README.read_text(encoding="utf-8")
    missing = [
        name for name in slugkit.__all__ if name != "__version__" and name not in text
    ]
    assert missing == []
