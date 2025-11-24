"""
Exemplo de implementação da API de busca de autores para o autocomplete.

Este arquivo mostra como implementar a rota /api/authors/search
que é usada pelo JavaScript do autocomplete.
"""
from flask import Blueprint, request, jsonify
from sqlalchemy import or_
from app.models import Author
from app.database import db

# Criar blueprint para as APIs
api_bp = Blueprint('api', __name__, url_prefix='/api')


@api_bp.route('/authors/search')
def search_authors():
    """
    API endpoint para buscar autores por nome.
    
    Query Parameters:
        q (str): Termo de busca (mínimo 2 caracteres)
        limit (int): Número máximo de resultados (padrão: 10)
    
    Returns:
        JSON: Lista de autores encontrados
        
    Example:
        GET /api/authors/search?q=jose&limit=5
        
        Response:
        [
            {
                "id": "uuid-string",
                "name": "José Saramago",
                "email": "jose@exemplo.com"
            },
            ...
        ]
    """
    query = request.args.get('q', '').strip()
    limit = request.args.get('limit', 10, type=int)
    
    # Validar parâmetros
    if len(query) < 2:
        return jsonify({
            'error': 'Query deve ter pelo menos 2 caracteres'
        }), 400
    
    if limit > 50:  # Limitar para evitar sobrecarga
        limit = 50
    
    try:
        # Buscar autores que contenham o termo no nome
        authors = db.session.query(Author).filter(
            Author.name.ilike(f'%{query}%')
        ).limit(limit).all()
        
        # Converter para formato JSON
        results = []
        for author in authors:
            results.append({
                'id': str(author.id),
                'name': author.name,
                'email': author.email,
                'date_of_birth': author.date_of_birth.isoformat() if author.date_of_birth else None
            })
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({
            'error': 'Erro interno do servidor'
        }), 500


@api_bp.route('/authors/<author_id>')
def get_author(author_id):
    """
    API endpoint para obter detalhes de um autor específico.
    
    Args:
        author_id (str): UUID do autor
    
    Returns:
        JSON: Dados do autor ou erro 404
    """
    try:
        author = db.session.get(Author, author_id)
        if not author:
            return jsonify({'error': 'Autor não encontrado'}), 404
        
        return jsonify({
            'id': str(author.id),
            'name': author.name,
            'email': author.email,
            'website': author.website,
            'date_of_birth': author.date_of_birth.isoformat() if author.date_of_birth else None
        })
        
    except Exception as e:
        return jsonify({'error': 'Erro interno do servidor'}), 500


# Exemplo de como registrar o blueprint na aplicação Flask
"""
# No arquivo app/__init__.py ou onde você configura a aplicação:

from app.api_examples.author_search import api_bp

def create_app():
    app = Flask(__name__)
    
    # ... outras configurações ...
    
    # Registrar o blueprint da API
    app.register_blueprint(api_bp)
    
    return app
"""