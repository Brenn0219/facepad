import os
import pandas as pd
import requests
from app.config import settings


class ExcelService:

    def extract_students(self, file_path: str) -> list:
        df = pd.read_excel(file_path)

        students = []

        for _, row in df.iterrows():
            full_name = row["Nome Completo"]
            cpf = str(row["CPF"])
            photo_url = row["Foto"]

            photo_path = self._download_photo(photo_url, cpf)

            students.append({
                "full_name": full_name,
                "cpf": cpf,
                "photo_path": photo_path
            })

        return students

    def _download_photo(self, url: str, cpf: str) -> str:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        if not os.path.exists(settings.IMG_PATH):
            os.makedirs(settings.IMG_PATH)

        photo_path = os.path.join(settings.IMG_PATH, f"{cpf}.jpg")

        with open(photo_path, "wb") as file:
            file.write(response.content)

        return photo_path