"""Actual offline Chromium research topic navigation, no network/media access."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT / "docs/index.html").as_uri()

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    try:
        for width in (1280, 360):
            context = browser.new_context(viewport={"width": width, "height": 800}, service_workers="block")
            # The static page requires no external resource or account.
            context.route("http**", lambda route: route.abort())
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(URL)
            search = page.locator("#topic-query")
            topics = page.locator("#topic-results li")
            groups = page.locator("#topic-results .guide-group")
            visible = page.locator("#topic-results li:visible")
            status = page.locator("#topic-status")
            expect(search).to_be_visible()
            count = topics.count()
            assert count == 24
            expect(visible).to_have_count(count)
            expect(status).to_have_text(f"{count} research topics")

            search.fill("HKX")
            expect(visible).to_have_count(2)
            expect(visible.nth(0)).to_contain_text("Skyrim Skeletons")
            expect(visible.nth(1)).to_contain_text("HKX Export")
            expect(status).to_have_text(f"2 of {count} research topics")
            expect(page.locator("#topic-results .guide-group:visible")).to_have_count(1)
            search.fill("VMD/MMD")
            expect(visible).to_have_count(1)
            expect(visible.first).to_contain_text("VMD/MMD Source Preparation")
            search.fill("root motion")
            expect(visible).to_have_count(1)
            expect(visible.first).to_contain_text("Root Motion")
            search.fill("runtime advanced")
            expect(visible).to_have_count(5)
            expect(page.locator("#topic-results .guide-group:visible")).to_have_count(1)
            search.fill("not-a-matching-topic-12345")
            expect(visible).to_have_count(0)
            expect(page.locator("#topic-empty")).to_be_visible()
            expect(status).to_have_text(f"0 of {count} research topics")
            # Canonical external sheet and project navigation remain available.
            expect(page.get_by_role("link", name="Open research sheet")).to_be_visible()
            page.locator("#topic-clear").press("Enter")
            expect(search).to_be_focused()
            expect(search).to_have_value("")
            expect(visible).to_have_count(count)
            expect(page.locator("#topic-empty")).not_to_be_visible()
            search.fill("Pandora")
            expect(visible).to_have_count(1)
            search.press("Escape")
            expect(search).to_be_focused()
            expect(search).to_have_value("")
            expect(visible).to_have_count(count)
            assert not errors, errors
            context.close()

        context = browser.new_context(java_script_enabled=False, service_workers="block")
        context.route("http**", lambda route: route.abort())
        page = context.new_page()
        page.goto(URL)
        expect(page.locator("#topic-search")).not_to_be_visible()
        expect(page.locator("#topic-results li:visible")).to_have_count(24)
        expect(page.get_by_role("link", name="Open research sheet")).to_be_visible()
        context.close()
        print("PASS offline desktop/mobile topic search, keyboard clear/Escape, canonical links and no-JavaScript fallback")
    finally:
        browser.close()
