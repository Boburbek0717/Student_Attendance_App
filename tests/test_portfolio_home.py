"""The public portfolio homepage renders owner facts and figures derived from published results."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.database import make_engine
from app.main import create_app
from app.portfolio_content import TUTOR, portfolio_figures
from app.result_content import RESULTS


class PortfolioHomeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.engine = make_engine(str(Path(directory.name) / "test.db"))
        self.addCleanup(self.engine.dispose)
        self.client = self.enterContext(TestClient(create_app(self.engine, session_secret="test-only-secret")))

    def test_figures_follow_the_published_results(self):
        figures = portfolio_figures()
        totals = sorted((row["ebrw"] + row["math"] for row in RESULTS), reverse=True)
        self.assertEqual(figures["count"], len(RESULTS))
        self.assertEqual([row["total"] for row in figures["ranked"]], totals)
        self.assertEqual(figures["best_total"], totals[0])
        self.assertEqual(figures["average"], f"{sum(totals) / len(totals):.1f}")
        self.assertEqual(figures["top_math_count"], sum(row["math"] == figures["top_math"] for row in RESULTS))
        for row in figures["ranked"]:  # a quoted note must be the student's own words
            if row["note"].startswith("“"):
                self.assertIn(row["note"].strip("“”"), row["quote"])

    def test_homepage_shows_tutor_scores_and_every_result(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn('<h1 id="pf-title"', page.text)
        self.assertIn(str(TUTOR["sat"]), page.text)
        self.assertIn(TUTOR["university"], page.text)
        self.assertIn("I help students get into Hungarian universities", page.text)
        self.assertIn("My students’ results", page.text)
        for row in RESULTS:
            self.assertIn(f'href="/results#result-{row["id"]}"', page.text)
            self.assertIn(f'<rect class="rec-scale__fill" width="{row["ebrw"] + row["math"] - 400}"', page.text)
        self.assertNotIn("style=", page.text)
        self.assertNotIn("<script", page.text)

    def test_contact_appears_only_when_configured(self):
        self.assertNotIn("t.me/", self.client.get("/").text)
        contact = {"label": "Message me on Telegram", "href": "https://t.me/example"}
        with patch.dict(TUTOR, contact=contact):
            page = self.client.get("/").text
        self.assertIn('href="https://t.me/example">Message me on Telegram', page)

    def test_results_page_lists_every_result_once(self):
        page = self.client.get("/results")
        self.assertEqual(page.status_code, 200)
        self.assertIn("My students’ results", page.text)
        for row in RESULTS:
            self.assertEqual(page.text.count(f'id="result-{row["id"]}"'), 1)
            if row.get("quote"):
                self.assertIn(f'<summary aria-label="Read {row["name"]}’s own words">', page.text)
        self.assertNotIn("style=", page.text)

    def test_resume_is_one_page_of_owner_facts(self):
        page = self.client.get("/resume")
        self.assertEqual(page.status_code, 200)
        for fact in (TUTOR["name"], str(TUTOR["sat"]), TUTOR["ielts"], TUTOR["scholarship"], TUTOR["email"]):
            self.assertIn(fact, page.text)
        for language, level in TUTOR["languages"]:
            self.assertIn(f"<dt>{language}</dt><dd>{level}</dd>", page.text)
        pdf = "/static/resume/boburbek-noraliyev-resume.pdf"
        self.assertIn(pdf, page.text)
        self.assertEqual(self.client.get(pdf).headers["content-type"], "application/pdf")

    def test_practice_and_portal_links_follow_the_switch(self):
        for path in ("/", "/results", "/resume"):
            page = self.client.get(path).text
            self.assertNotIn('href="/questions"', page, path)
            self.assertNotIn('href="/login"', page, path)
        with patch.dict(TUTOR, app_links=True):
            for path in ("/", "/results"):
                page = self.client.get(path).text
                self.assertIn('href="/questions"', page, path)
                self.assertIn('href="/login"', page, path)

    def test_page_assets_are_served_locally(self):
        page = self.client.get("/").text
        for path in ("/static/portfolio.css", "/static/fonts/source-serif-4-latin.woff2",
                     "/static/fonts/public-sans-latin.woff2", "/static/portfolio/szeged-university-bolyai.jpg"):
            self.assertIn(path, page)
            self.assertEqual(self.client.get(path).status_code, 200, path)


if __name__ == "__main__":
    unittest.main()
