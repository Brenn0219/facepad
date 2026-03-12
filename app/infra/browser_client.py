from playwright.sync_api import sync_playwright
import os
from app.config import settings

class BrowserClient:

    def __init__(self, headless=False):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=headless)
        
        if not os.path.exists(settings.DOWNLOAD_PATH):
            os.makedirs(settings.DOWNLOAD_PATH)

        self.context = self.browser.new_context(accept_downloads=True, ignore_https_errors=True)
        self.page = self.context.new_page()
        self.page.set_default_timeout(60000)

    def get_page(self):
        return self.page