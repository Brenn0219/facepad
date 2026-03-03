from openpyxl import load_workbook
from app.infra.sharepoint_client import SharepointClient
from app.infra.sqlite_repository import SQLiteRepository

class ExcelService:

    def __init__(self):
        self.repository = SQLiteRepository()

    def process_students(self):
        file_stream = SharepointClient.download_spreadsheet()
        workbook = load_workbook(file_stream)
        sheet = workbook.active

        for row in sheet.iter_rows(min_row=2):
            student_id = row[0].value  
            name = row[5].value        
            cpf = row[6].value         
            photo_url = row[8].value    

            if not student_id:
                continue

            if self.repository.is_processed(student_id):
                continue

            print(f"Processando aluno: {name} - {cpf}")

            # cadastrar_no_zkbio(name, cpf, photo_url)

            self.repository.mark_as_processed(student_id)