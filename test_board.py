#!/usr/bin/env python3
"""Dependency-free checks for the static kitchen board's content and behavior."""
from pathlib import Path
import re
import unittest

PAGE = Path(__file__).with_name("index.html")


class KitchenBoardTests(unittest.TestCase):
    def test_page_has_fictional_orders_and_valid_initial_statuses(self):
        html = PAGE.read_text(encoding="utf-8")
        orders = re.findall(r'<article class="order-card"[^>]*data-status="(New|Preparing|Ready)"', html)
        self.assertGreaterEqual(len(orders), 3)
        self.assertEqual(orders[0], "New")
        self.assertEqual(orders.count("New"), len(orders))
        for name in ("Miso ramen", "Garden bowl", "Crispy tofu tacos"):
            self.assertIn(name, html)

    def test_page_advances_status_and_disables_at_ready(self):
        html = PAGE.read_text(encoding="utf-8")
        self.assertIn("const statuses = ['New', 'Preparing', 'Ready']", html)
        self.assertIn("card.dataset.status = nextStatus", html)
        self.assertIn("button.disabled = nextIndex === statuses.length - 1", html)
        self.assertIn("button.textContent = nextIndex === statuses.length - 1 ? 'Complete' : 'Advance order'", html)

    def test_page_is_self_contained_and_does_not_persist_state(self):
        html = PAGE.read_text(encoding="utf-8")
        self.assertNotRegex(html, r'<script[^>]+src=')
        self.assertNotRegex(html, r'<link[^>]+href=["\']https?://')
        self.assertNotRegex(html, r'\b(fetch|localStorage|sessionStorage|XMLHttpRequest)\b')


if __name__ == "__main__":
    unittest.main(verbosity=2)
