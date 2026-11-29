import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import expansion_contract_audit as audit


class ExpansionContractAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.bp, self.rp = root / "bp", root / "rp"
        (self.bp / "items/00akumanomi").mkdir(parents=True)
        (self.bp / "items/moves").mkdir(parents=True)
        (self.bp / "scripts").mkdir(parents=True)
        (self.rp / "textures/items").mkdir(parents=True)
        for name in ("fruit", "move"):
            (self.rp / f"textures/items/{name}.png").write_bytes(b"test")
        (self.rp / "textures/item_texture.json").write_text(json.dumps({
            "texture_data": {
                "fruit": {"textures": "textures/items/fruit"},
                "move": {"textures": "textures/items/move"}
            }
        }))
        fruit = {
            "minecraft:item": {
                "description": {
                    "identifier": "op_test:fruit",
                    "menu_category": {"category": "items"}
                },
                "components": {
                    "minecraft:icon": {"texture": "fruit"},
                    "minecraft:custom_components": ["op_test:fruit_use"]
                }
            }
        }
        move = {
            "minecraft:item": {
                "description": {
                    "identifier": "op_test:fruit_move",
                    "menu_category": {"category": "none"}
                },
                "components": {
                    "minecraft:icon": {"texture": "move"},
                    "minecraft:custom_components": ["op_test:move_use"]
                }
            }
        }
        (self.bp / "items/00akumanomi/fruit.json").write_text(json.dumps(fruit))
        (self.bp / "items/moves/fruit_move.json").write_text(json.dumps(move))
        (self.bp / "scripts/main.js").write_text(
            'registerCustomComponent("op_test:fruit_use", {});'
            'registerCustomComponent("op_test:move_use", {});'
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_pack_contract(self):
        self.assertEqual(audit.run_audit(self.bp, self.rp)["summary"]["errors"], 0)

    def test_hidden_fruit_detected(self):
        path = self.bp / "items/00akumanomi/fruit.json"
        data = json.loads(path.read_text())
        data["minecraft:item"]["description"]["menu_category"]["category"] = "none"
        path.write_text(json.dumps(data))
        codes = {x["code"] for x in audit.run_audit(self.bp, self.rp)["issues"]}
        self.assertIn("FRUIT_CREATIVE_CATEGORY", codes)

    def test_unregistered_component_detected(self):
        (self.bp / "scripts/main.js").write_text(
            'registerCustomComponent("op_test:fruit_use", {});'
        )
        codes = {x["code"] for x in audit.run_audit(self.bp, self.rp)["issues"]}
        self.assertIn("CUSTOM_COMPONENT_UNREGISTERED", codes)

    def test_missing_texture_detected(self):
        (self.rp / "textures/item_texture.json").write_text(json.dumps({
            "texture_data": {
                "fruit": {"textures": "textures/items/missing"},
                "move": {"textures": "textures/items/move"}
            }
        }))
        codes = {x["code"] for x in audit.run_audit(self.bp, self.rp)["issues"]}
        self.assertIn("ITEM_TEXTURE_FILE_MISSING", codes)


if __name__ == "__main__":
    unittest.main()
