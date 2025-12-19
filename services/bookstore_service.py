import requests
from config import BASE_URL, TIMEOUT

class BookStoreService:
    """
    Classe responsável por gerenciar as operações relacionadas à livraria.
    """
    
    def __init__(self):
        self.base_url = f"{BASE_URL}/BookStore/v1"
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    
    def get_books(self):
        """
        Obtém a lista de livros disponíveis.
        
        Returns:
            Response: Resposta da requisição contendo a lista de livros
        """
        return requests.get(
            f"{self.base_url}/Books",
            headers=self.headers,
            timeout=TIMEOUT
        )
    
    def rent_books(self, user_id, isbns, token):
        """
        Aluga livros para um usuário.
        
        Args:
            user_id (str): ID do usuário
            isbns (list): Lista de ISBNs dos livros a serem alugados
            token (str): Token de autenticação
            
        Returns:
            Response: Resposta da requisição
        """
        headers = self.headers.copy()
        headers["Authorization"] = f"Bearer {token}"
        
        payload = {
            "userId": user_id,
            "collectionOfIsbns": [{"isbn": isbn} for isbn in isbns]
        }
        
        return requests.post(
            f"{self.base_url}/Books",
            json=payload,
            headers=headers,
            timeout=TIMEOUT
        )
    
    def get_book(self, isbn):
        """
        Obtém informações de um livro específico.
        
        Args:
            isbn (str): ISBN do livro
            
        Returns:
            Response: Resposta da requisição
        """
        return requests.get(
            f"{self.base_url}/Book?ISBN={isbn}",
            headers=self.headers,
            timeout=TIMEOUT
        )
    
    def delete_books(self, user_id, token):
        """
        Remove todos os livros de um usuário.
        
        Args:
            user_id (str): ID do usuário
            token (str): Token de autenticação
            
        Returns:
            Response: Resposta da requisição
        """
        headers = self.headers.copy()
        headers["Authorization"] = f"Bearer {token}"
        
        return requests.delete(
            f"{self.base_url}/Books?UserId={user_id}",
            headers=headers,
            timeout=TIMEOUT
        )
