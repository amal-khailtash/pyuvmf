from pathlib import Path
from typing import Any
import json

from json_schema_to_pydantic import create_model

schema: dict[str, Any] = json.loads(Path("uvmf_schema-2023.1.json").read_text())

# Generate your Pydantic model
UVMF = create_model(schema)

uvmf = UVMF()
