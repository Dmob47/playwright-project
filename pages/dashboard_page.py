from playwright.sync_api import Page

class DashboardPage:
    def __init__(self,page):
        self.page = page
        self.dashboard_link = page.get_by_role("link", name="Dashboard")
        self.graphical_dashboard = page.get_by_text("Graphical Tabular AI")

    def verify_dashboard_page(self):
        self.dashboard_link.click()
        self.graphical_dashboard.wait_for(state="visible", timeout=5000)

        
