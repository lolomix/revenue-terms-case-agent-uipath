import unittest

from revenue_terms_case_agent.case_workflow import run_case


class RevenueTermsCaseAgentTests(unittest.TestCase):
    def test_high_risk_contract_routes_to_multi_owner_review(self):
        case = run_case(
            "Payment is Net 90 after acceptance. Customer may terminate for convenience "
            "without cause with 30 days notice. Additional support is included at no charge.",
            customer_name="Acme",
        )

        self.assertGreaterEqual(case.risk_score, 70)
        self.assertEqual(case.route, "business_legal_finance_review")
        self.assertIn("Finance", {task.owner_role for task in case.review_tasks})
        self.assertIn("Legal", {task.owner_role for task in case.review_tasks})

    def test_low_risk_contract_routes_to_normal_approval(self):
        case = run_case("Customer pays Net 30 from invoice date. Scope changes require written change order.")

        self.assertEqual(case.risk_score, 0)
        self.assertEqual(case.route, "normal_approval")
        self.assertEqual(len(case.findings), 0)

    def test_summary_mentions_top_action(self):
        case = run_case("Customer will pay after acceptance at its sole discretion.")

        self.assertIn("Risk score", case.final_summary)
        self.assertIn("Next move", case.final_summary)


if __name__ == "__main__":
    unittest.main()
