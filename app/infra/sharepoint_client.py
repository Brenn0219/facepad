import requests
from io import BytesIO
from app.config.settings import settings

class SharepointClient:

    @staticmethod
    def download_spreadsheet() -> BytesIO:
        response = requests.get(
            settings.SHAREPOINT_SPREADSHEET,
            verify=False  
        )

        response.raise_for_status()
        return BytesIO(response.content)