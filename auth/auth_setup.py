# generate_auth.py
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()

    # MAKE A STEP BY STEP PROCEDURE ON HOW YOU NORMALLY LOGIN
    page.goto("https://example.com/login")
    # login manually

    context.storage_state(path="auth/auth.json")
    browser.close()