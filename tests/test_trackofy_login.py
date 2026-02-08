import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
import time


def test_example(page: Page) -> None:
    login_page = LoginPage(page)
    page.goto("https://v6.trackofy.com/")
    login_page.login("tarun_01", "Tarun@123")
    time.sleep(3)
    # page.get_by_role("textbox", name="User Name").click()
    # page.get_by_role("textbox", name="User Name").fill("tarun_01")
    # page.get_by_role("textbox", name="Password").click()
    # page.get_by_role("textbox", name="Password").fill("Tarun@123")
    # page.get_by_role("button", name="Log in").click()
    # expect(page.get_by_role("link", name="Dashboard").first).to_be_visible()
    # expect(page.get_by_role("link", name="Unit").first).to_be_visible()
    # expect(page.get_by_role("link", name="Tracking").nth(1)).to_be_visible()
    # expect(page.get_by_role("link", name="Reports").first).to_be_visible()
    # expect(page.get_by_role("link", name="Settings").first).to_be_visible()
    # expect(page.get_by_role("link", name="Administrator").first).to_be_visible()
    # expect(page.get_by_role("link", name="Video Telematics").first).to_be_visible()
    # expect(page.get_by_text("power_settings_new").first).to_be_visible()
    # page.get_by_text("power_settings_new").first.click()
    # page.get_by_role("button", name="Logout").click()
