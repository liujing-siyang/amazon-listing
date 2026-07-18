from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents" / "skills" / "amazon-listing-optimizer" / "SKILL.md"
AGENT = ROOT / ".agents" / "skills" / "amazon-listing-optimizer" / "agents" / "openai.yaml"
CONTRACT = ROOT / ".agents" / "skills" / "amazon-listing-optimizer" / "references" / "listing-output-contract.md"


class ListingSkillContractTests(unittest.TestCase):
    def test_listing_skill_exists_and_absorbs_requested_frameworks(self):
        self.assertTrue(SKILL.exists())
        self.assertTrue(AGENT.exists())
        text = SKILL.read_text(encoding="utf-8")

        for skill_name in [
            "amazon-listing-optimization",
            "amazon-a-plus-content",
            "amazon-backend-keywords",
            "amazon-search-optimization",
            "amazon-listing-images",
        ]:
            self.assertIn(skill_name, text)

        self.assertIn("Do not absorb other Nexscope Amazon-Skills", text)
        self.assertIn("amazon-agent-orchestrator", text)

    def test_listing_output_contract_declares_unified_operating_fields(self):
        self.assertTrue(CONTRACT.exists())
        text = CONTRACT.read_text(encoding="utf-8")

        for field_name in [
            "ready_to_use_listing",
            "keyword_coverage_report",
            "eight_dimension_audit",
            "backend_search_terms",
            "a_plus_plan",
            "image_brief",
            "search_optimization_notes",
        ]:
            self.assertIn(field_name, text)

        self.assertIn("250-byte", text)
        self.assertIn("Amazon operations system", text)


if __name__ == "__main__":
    unittest.main()
