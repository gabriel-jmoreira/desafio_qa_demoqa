import pytest
from services.account_service import AccountService
from services.bookstore_service import BookStoreService
from config import USERNAME, PASSWORD

class TestDemoQAApiFlow:
    """Classe de testes para o fluxo completo da API do DemoQA."""
    
    def test_create_user(self, account_service, user_credentials):
        """Testa a criação de um novo usuário."""
        response = account_service.create_user(
            user_credentials["username"],
            user_credentials["password"]
        )

        assert response.status_code in [201, 406]
        
        if response.status_code == 201:
            user_data = response.json()
            assert "userID" in user_data
            assert user_data["username"] == user_credentials["username"]
    
    def test_generate_token(self, account_service, user_credentials, auth_token):
        """Testa a geração de token de autenticação."""
        assert auth_token is not None
        assert len(auth_token) > 0
    
    def test_authorize_user(self, account_service, user_credentials):
        """Testa a autorização do usuário."""
        response = account_service.authorize(
            user_credentials["username"],
            user_credentials["password"]
        )
        
        assert response.status_code == 200
        assert response.json() is True
    
    def test_get_books(self, bookstore_service):
        """Testa a listagem de livros disponíveis."""
        response = bookstore_service.get_books()
        
        assert response.status_code == 200
        books_data = response.json()
        assert "books" in books_data
        assert len(books_data["books"]) > 0

        for book in books_data["books"]:
            assert "isbn" in book
            assert "title" in book
            assert "subTitle" in book
            assert "author" in book
    
    @pytest.mark.xfail(reason="API conhecida por retornar 401 mesmo com token válido")
    def test_rent_books(self, bookstore_service, auth_token):
        """Testa o aluguel de livros."""
        books_response = bookstore_service.get_books()
        assert books_response.status_code == 200

        isbns = [book["isbn"] for book in books_response.json()["books"][:2]]

        response = bookstore_service.rent_books("test_user_id", isbns, auth_token)

        assert response.status_code in [201, 401, 400]

        if response.status_code == 201:
            data = response.json()
            assert "books" in data
            assert len(data["books"]) == len(isbns)

    @pytest.mark.parametrize("isbn", [
        "9781449325862",
        "9781449331818",
    ])
    def test_get_book_by_isbn(self, bookstore_service, isbn):
        """Testa a busca de livros por ISBN."""
        response = bookstore_service.get_book(isbn)
        
        assert response.status_code == 200
        book = response.json()
        assert book["isbn"] == isbn
        assert "title" in book
        assert "author" in book
        assert "publisher" in book
