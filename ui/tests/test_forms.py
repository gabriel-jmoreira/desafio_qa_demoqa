import os
import sys
import random
import string
import pytest
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page import HomePage
from pages.forms_page import FormsPage

class TestPracticeForm:
    """Testes para o formulário de prática do DemoQA."""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver, home_page, forms_page):
        """Configuração inicial para os testes."""
        self.driver = driver
        self.home_page = home_page
        self.forms_page = forms_page
    
    def test_fill_practice_form(self):
        """Testa o preenchimento e submissão do formulário de prática."""
        def rand_str(n: int) -> str:
            return "".join(random.choices(string.ascii_letters, k=n))

        first_name = f"{rand_str(6)}"
        last_name = f"{rand_str(8)}"
        email = f"{rand_str(6).lower()}@example.com"
        gender = random.choice(["Male", "Female", "Other"])
        mobile = "".join(random.choices(string.digits, k=10))

        file_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "data",
            "upload.txt",
        )
        assert os.path.exists(file_path), "Arquivo upload.txt não encontrado em ui/data"

        (self.home_page
            .open()
            .navigate_to_forms()
            .open_practice_form())

        (self.forms_page
            .fill_personal_info(
                first_name=first_name,
                last_name=last_name,
                email=email,
                gender=gender,
                mobile=mobile,
            )
            .set_date_of_birth("10 Oct 1999")
            .add_subject("Maths")
            .select_hobbies(sports=True, reading=True, music=False)
            .fill_address("Rua de Teste, 123")
            .select_state_and_city("NCR", "Delhi")
            .upload_file(file_path)
            .submit_form())

        assert self.forms_page.is_submission_successful(), "O modal de sucesso não foi exibido"

        self.forms_page.close_modal()
