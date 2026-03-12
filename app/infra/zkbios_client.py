import os
import time
import requests

from playwright.sync_api import TimeoutError
from app.config import settings


class ZKBioClient:

    def __init__(self, context, repository):
        self.context = context
        self.repository = repository
        self.page = None
        
        self.url = settings.ZKBIO_URL
        self.user = settings.ZKBIO_USER
        self.password = settings.ZKBIO_PASSWORD

        self.base_dir = os.getcwd()
        self.photos_dir = os.path.join(self.base_dir, "img")

        os.makedirs(self.photos_dir, exist_ok=True)

        self.frame = None


    def login(self):
        print("🔐 Realizando login no ZKBio...")

        self.page = self.context.new_page()

        self.page.goto(
            self.url,
            wait_until="domcontentloaded"
        )

        self.page.fill("#username", self.user)
        self.page.fill("#password", self.password)

        self.page.click("button.login_form_button")

        print("⏳ Aguardando autenticação...")

        self.page.wait_for_load_state("networkidle")

        print("✅ Login realizado.")

    def navigate_to_students(self):
        print("📂 Navegando até menu de alunos...")

        self.page.locator("div.current-module").hover()
        self.page.wait_for_timeout(2000)

        for frame in self.page.frames:
            if self.url.split("//")[1].split(":")[0] in frame.url and "bio" not in frame.url:
                self.frame = frame
                break

        if not self.frame:
            raise Exception("Iframe principal não encontrado.")

        print("📁 Abrindo menu Personnel")

        self.frame.locator("span:has-text('Personnel')").click()
        self.page.wait_for_timeout(2000)

        print("📁 Abrindo menu Alunos")

        self.frame.locator(
            "td.standartTreeRow span:has-text('Alunos(')"
        ).first.click()

        self.page.wait_for_timeout(2000)

    def import_student(self, student):
        cpf = student["cpf"]
        photo_path = student["photo_path"]

        if self.repository.exists(cpf):
            print(f"⚠️ CPF {cpf} já existe no banco.")
            self._cleanup_photo(cpf)
            return

        modal = self._ensure_modal()

        name_parts = student["full_name"].split()
        first_name = name_parts[0]
        last_name = " ".join(name_parts[1:]) if len(name_parts) > 1 else ""

        print(f"👤 Cadastrando aluno: {student['full_name']}")

        modal.locator("#pers_pin_register_id").fill("")
        modal.locator("input[name='name']").fill("")
        modal.locator("input[name='lastName']").fill("")

        modal.locator("#pers_pin_register_id").fill(cpf)
        modal.locator("input[name='name']").fill(first_name)
        modal.locator("input[name='lastName']").fill(last_name)

        if not photo_path or not os.path.exists(photo_path):
            print("⛔ Foto não encontrada.")
            return

        modal.locator("input[type='file']").set_input_files(photo_path)

        save_button = modal.locator("button:has-text('Save and New')")
        save_button.click()

        print("💾 Salvando aluno...")

        self.page.wait_for_timeout(2000)

        if modal.locator("text=The object already exists.").count() > 0:
            print("⚠️ Aluno já cadastrado no ZKBio.")

            self.repository.save(student["full_name"], cpf)

            self._cleanup_photo(cpf)
            return

        self.repository.save(student["full_name"], cpf)

        print("✅ Aluno cadastrado com sucesso.")

        self._cleanup_photo(cpf)

    def _ensure_modal(self):

        if self.page.locator("div.layui-layer:visible").count() == 0:

            print("🪟 Abrindo modal de cadastro.")

            self.frame.locator(
                "div.dhxtoolbar_text",
                has_text="New"
            ).click()

            self.page.wait_for_selector(
                "div.layui-layer:visible",
                timeout=10000
            )

        modal = self.page.locator("div.layui-layer:visible")

        modal.locator("#pers_pin_register_id").wait_for()

        return modal

    def _cleanup_photo(self, cpf: str):

        photo_path = os.path.join(self.photos_dir, f"{cpf}.jpg")

        if not os.path.exists(photo_path):
            return

        try:
            os.remove(photo_path)
            print(f"🗑️ Foto removida: {cpf}.jpg")

        except PermissionError:
            time.sleep(2)

            if os.path.exists(photo_path):
                os.remove(photo_path)
                print(f"🗑️ Foto removida após retry: {cpf}.jpg")