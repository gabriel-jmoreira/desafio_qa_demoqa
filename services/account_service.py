import requests
from config import BASE_URL, TIMEOUT

class AccountService:
    """
    Classe responsável por gerenciar as operações relacionadas à conta do usuário.
    """
    
    def __init__(self):
        self.base_url = f"{BASE_URL}/Account/v1"
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    
    def create_user(self, username, password):
        """
        Cria um novo usuário.
        
        Args:
            username (str): Nome de usuário
            password (str): Senha do usuário
            
        Returns:
            Response: Resposta da requisição
        """
        payload = {
            "userName": username,
            "password": password
        }
        return requests.post(
            f"{self.base_url}/User",
            json=payload,
            timeout=TIMEOUT
        )
    
    def generate_token(self, username, password):
        """
        Gera um token de autenticação.
        
        Args:
            username (str): Nome de usuário
            password (str): Senha do usuário
            
        Returns:
            Response: Resposta da requisição contendo o token
        """
        payload = {
            "userName": username,
            "password": password
        }
        return requests.post(
            f"{self.base_url}/GenerateToken",
            json=payload,
            timeout=TIMEOUT
        )
    
    def authorize(self, username, password):
        """
        Verifica se o usuário está autorizado.
        
        Args:
            username (str): Nome de usuário
            password (str): Senha do usuário
            
        Returns:
            Response: Resposta da requisição
        """
        payload = {
            "userName": username,
            "password": password
        }
        return requests.post(
            f"{self.base_url}/Authorized",
            json=payload,
            timeout=TIMEOUT
        )
    
    def get_user(self, user_id, token):
        """
        Obtém informações do usuário.
        
        Args:
            user_id (str): ID do usuário
            token (str): Token de autenticação
            
        Returns:
            Response: Resposta da requisição
        """
        headers = self.headers.copy()
        headers["Authorization"] = f"Bearer {token}"
        
        return requests.get(
            f"{self.base_url}/User/{user_id}",
            headers=headers,
            timeout=TIMEOUT
        )
