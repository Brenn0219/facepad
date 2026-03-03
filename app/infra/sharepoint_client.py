import os
from app.config import settings

class SharepointClient:

    def __init__(self, page):
        self.page = page

    def login(self):
        self.page.goto(settings.SHAREPOINT_URL)

        self.page.fill('input[type="email"]', settings.SHAREPOINT_USER)
        self.page.click('input[type="submit"]')

        self.page.fill('input[type="password"]', settings.SHAREPOINT_PASSWORD)
        self.page.click('input[type="submit"]')

    def download_excel(self):
        with self.page.expect_download() as download_info:
            self.page.click("text=Download")

        download = download_info.value
        file_path = os.path.join(settings.DOWNLOAD_PATH, download.suggested_filename)
        download.save_as(file_path)

        return file_path