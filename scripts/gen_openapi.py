import json
from pathlib import Path

from app.main import app


def main() -> None:
    output_dir = Path("docs")
    output_dir.mkdir(parents=True, exist_ok=True)
    schema = app.openapi()
    (output_dir / "openapi.json").write_text(json.dumps(schema, indent=2))


if __name__ == "__main__":
    main()
