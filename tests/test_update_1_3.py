import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from generate_catalog_consumers import equipment_rewards


class UpdateCompatibilityTests(unittest.TestCase):
    def test_all_published_identifiers_are_preserved(self):
        baseline = json.loads((ROOT / 'tests/fixtures/release_1_1_ids.json').read_text())
        catalog = json.loads((ROOT / 'data/canonical_catalog.json').read_text())
        current = {
            'locations': {x['display_name']: x['stable_id'] for x in catalog['checks']},
            'items': {**{x['display_name']: x['stable_id'] for x in catalog['rewards']},
                      **{x['name']: x['id'] for x in equipment_rewards(catalog)}},
        }
        for kind, records in baseline.items():
            for name, identifier in records.items():
                with self.subTest(kind=kind, name=name):
                    self.assertEqual(identifier, current[kind][name])

    def test_new_checks_exclude_internal_entities_and_legendary_rewards(self):
        catalog = json.loads((ROOT / 'data/canonical_catalog.json').read_text())
        objects = {x['key']: x for x in catalog['objects']}
        new = [x for x in catalog['checks'] if 8407300 <= x['stable_id'] < 8407400]
        self.assertEqual(67, len(new))
        targets = {objects[x['trigger']['target_key']]['internal_name'] for x in new}
        self.assertTrue({'Wingling', 'SerpentWormSegment', 'PetFrog', 'PandoriumScepter'} <= targets)
        self.assertTrue({'LegendaryScepter', 'SerpentWormTail', 'CowMount', 'InvisibleTrailerWallThin'}.isdisjoint(targets))
