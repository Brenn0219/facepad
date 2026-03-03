import time
from app.infra.excel_service import ExcelService
from app.config.settings import settings

class Worker:

    def __init__(self):
        self.excel_service = ExcelService()

    def run(self):
        while True:
            try:
                print("Verificando planilha...")
                self.excel_service.process_students()
            except Exception as e:
                print("Erro:", e)

            time.sleep(settings.POLLING_INTERVAL)