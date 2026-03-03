import os
import time

from app.config.settings import LOOP_INTERVAL
from app.infra.browser_client import BrowserClient
from app.infra.sharepoint_client import SharepointClient
from app.infra.excel_service import ExcelService
# from app.infra.zkbios_client import ZKBioClient
from app.repository.sqlite_repository import StudentRepository


class Application:

    def __init__(self):
        self.browser = BrowserClient(headless=False)
        self.page = self.browser.get_page()

        self.sharepoint = SharepointClient(self.page)
        # self.zkbio = ZKBioClient(self.page)
        self.excel_service = ExcelService()
        self.repository = StudentRepository()

    def start(self):
        print("Starting automation...")

        # Initial login (keeps session active)
        self.sharepoint.login()
        # self.zkbio.login()

        while True:
            try:
                self._execute_cycle()
            except Exception as error:
                print(f"Cycle error: {error}")

            time.sleep(LOOP_INTERVAL)

    def _execute_cycle(self):
        print("Downloading spreadsheet...")

        file_path = self.sharepoint.download_excel()

        students = self.excel_service.extract_students(file_path)

        for student in students:
            if not self.repository.exists(student["cpf"]):
                print(f"Importing student: {student['full_name']}")

                # self.zkbio.import_student(student)
                self.repository.save(
                    student["full_name"],
                    student["cpf"]
                )

        os.remove(file_path)
        print("Cycle completed.")


if __name__ == "__main__":
    app = Application()
    app.start()