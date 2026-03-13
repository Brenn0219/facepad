import os
import time

from app.config.settings import LOOP_INTERVAL
from app.infra.browser_client import BrowserClient
from app.infra.sharepoint_client import SharepointClient
from app.service.excel_service import ExcelService
from app.infra.zkbios_client import ZKBioClient
from app.repository.sqlite_repository import StudentRepository

LOOP_INTERVAL = 300

class Application:

    def __init__(self):
        self.browser = BrowserClient(headless=False)

        self.sharepoint_page = self.browser.context.new_page()

        self.sharepoint = SharepointClient(self.sharepoint_page)
        self.repository = StudentRepository()
        self.zkbio = ZKBioClient(self.browser.context,self.repository)
        self.excel_service = ExcelService(self.browser.context, self.repository)

    def start(self):
        print("Realizando login no SharePoint...")
        self.sharepoint.login()

        print("Baixando planilha do SharePoint...")
        file_path = self.sharepoint.download_excel()

        print("Extraindo dados da planilha...")
        students = self.excel_service.extract_students(file_path)

        print(f"{len(students)} alunos encontrados.")

        os.remove(file_path)

        print("Realizando login no ZKBio...")
        self.zkbio.login()
        self.zkbio.navigate_to_students()

        print("Iniciando importação de alunos...")

        for student in students:

            if not self.repository.exists(student["cpf"]):

                print(f"Importando aluno: {student['full_name']}")

                try:
                    self.zkbio.import_student(student)

                    self.repository.save(
                        student["full_name"],
                        student["cpf"]
                    )

                except Exception as error:
                    print(f"Erro ao importar aluno {student['cpf']}: {error}")

        print("Processo finalizado.")
    
    def run(self):
        while True:
            print("🚀 Iniciando ciclo da automação...")

            try:
                self.start()

            except Exception as error:
                print(f"❌ Erro no ciclo: {error}")

            print("⏳ Aguardando 5 minutos para próximo ciclo...")
            time.sleep(LOOP_INTERVAL)

if __name__ == "__main__":
    app = Application()
    app.run()