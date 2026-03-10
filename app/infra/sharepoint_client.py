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

        # Se sessão expirou, reloga
        if "Authenticate.aspx" in self.page.url:
            print("Sessão expirada. Autenticando novamente...")
            self.login()

        self.page.wait_for_load_state("networkidle")

        print("Solicitando arquivo Excel...")

        with self.page.expect_download() as download_info:
            self.page.goto(settings.SHAREPOINT_URL)

        download = download_info.value

        file_path = os.path.join(
            settings.DOWNLOAD_PATH,
            "students.xlsx"
        )

        download.save_as(file_path)

        print(f"Arquivo baixado: {file_path}")

        return file_path