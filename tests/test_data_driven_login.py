import re
from playwright.sync_api import Page, expect
import pytest
import csv

def load_test_data():
    test_data = []
    with open('./test_login_accounts/data.csv', newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            test_data.append(row)
    return test_data
# @pytest.mark.parametrize("username,password", load_test_data())

def get_json_data():
    import json
    with open('./test_login_accounts/data.json') as json_file:
        data = json.load(json_file)
        return [(item['username'], item['password']) for item in data]
@pytest.mark.parametrize("username,password", get_json_data())
# @pytest.mark.parametrize("username,password", [
#     ("tarun_01", "Tarun@123"),
#     ("food_dep", "123456"),
#     ("GREAVES", "123456")
# ])

def test_example(page: Page,username,password) -> None:
    page.goto("https://v6.trackofy.com/")
    page.get_by_role("textbox", name="User Name").click()
    page.get_by_role("textbox", name="User Name").fill(username)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Log in").click()
    expect(page.get_by_text("menuhomeHomedashboardDashboardcommuteUnitpublicTrackingbar_chartReportssettingsS")).to_be_visible()
