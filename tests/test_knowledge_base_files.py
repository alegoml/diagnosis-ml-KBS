"""Basic check of the knowledge-base files.

Every .json file in the knowledge_base folder must be valid JSON and contain a list.
The real rule tests (contract 2, "Rule tests") will be added by the team.
"""

import json

from doctor_ml.loader import KNOWLEDGE_BASE_DIR


def test_every_knowledge_base_file_is_a_json_list():
    json_files = list(KNOWLEDGE_BASE_DIR.rglob("*.json"))
    assert json_files, "no .json files found in the knowledge base"

    for path in json_files:
        content = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(content, list), f"{path.name} must contain a JSON list"
