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

        try:
            self.page.wait_for_selector("#idSIButton9", timeout=5000)
            self.page.click("#idSIButton9")
        except:
            pass

    def download_excel(self):
        if "Authenticate.aspx" in self.page.url:
            print("Session expired. Re-authenticating...")
            self.login()

        self.page.wait_for_load_state("networkidle")

        print("Solicitando arquivo Excel...")

        try:
            self.page.goto(settings.SHAREPOINT_URL, wait_until="commit")
        except Exception as e:
            if "Download is starting" not in str(e):
                raise

        download = self.page.wait_for_event("download")

        file_path = os.path.join(
            settings.DOWNLOAD_PATH,
            "students.xlsx"
        )

        download.save_as(file_path)

        print(f"Arquivo baixado: {file_path}")

        return file_path