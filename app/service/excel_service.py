import os
import pandas as pd

class ExcelService:

    def __init__(self, context, repository):
        self.context = context
        self.repository = repository

        self.base_dir = os.getcwd()
        self.photos_dir = os.path.join(self.base_dir, "img")

        os.makedirs(self.photos_dir, exist_ok=True)

    def extract_students(self, file_path: str) -> list:

        df = pd.read_excel(file_path)

        students = []

        for _, row in df.iterrows():

            full_name = row["Nome Completo"]
            cpf = str(row["CPF"])
            photo_url = row["Foto"]

            photo_path = self._download_photo(photo_url, cpf)

            if not photo_path:
                continue

            if self.repository.exists(cpf):
                print(f"⏭️ CPF {cpf} já processado. Ignorando.")
                continue

            students.append({
                "full_name": full_name,
                "cpf": cpf,
                "photo_path": photo_path
            })

        return students


    def _download_photo(self, url, cpf):

        if not url or str(url).strip() == "":
            print("⚠️ URL da foto vazia.")
            return None

        try:
            response = self.context.request.get(url)

            if response.status in [403, 404]:
                print(f"⛔ Foto indisponível ({response.status}) para CPF {cpf}. Pulando aluno.")
                return None

            if response.status != 200:
                print(f"❌ Erro inesperado ao acessar foto ({response.status}).")
                return None

            path = os.path.join(self.photos_dir, f"{cpf}.jpg")

            with open(path, "wb") as f:
                f.write(response.body())

            print(f"📸 Foto baixada: {cpf}.jpg")

            return path

        except Exception as e:
            print(f"❌ Erro ao baixar foto: {e}")
            return None