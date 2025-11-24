"""
Book forms for the Book Organizer application.
"""
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, HiddenField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, NumberRange, ValidationError
from datetime import date
import re


class BookForm(FlaskForm):
    """
    Form for creating and editing book records.
    
    Fields:
        title: Book title (required, 1-200 characters)
        publication_year: Year of publication (required, 1000-current year + 1)
        isbn: ISBN number (optional, valid ISBN-10 or ISBN-13 format)
        authors_input: Text input for author autocomplete/typeahead
        authors_selected: Hidden field storing selected author IDs as JSON
        publisher_id: Publisher selection (required)
    """
    
    title = StringField(
        'Título',
        validators=[
            DataRequired(message='Título é obrigatório'),
            Length(min=1, max=200, message='Título deve ter entre 1 e 200 caracteres')
        ],
        render_kw={'placeholder': 'Digite o título do livro'}
    )
    
    publication_year = IntegerField(
        'Ano de Publicação',
        validators=[
            DataRequired(message='Ano de publicação é obrigatório'),
            NumberRange(
                min=1000, 
                max=date.today().year + 1,
                message=f'Ano deve estar entre 1000 e {date.today().year + 1}'
            )
        ],
        render_kw={'placeholder': f'Ex: {date.today().year}'}
    )
    
    isbn = StringField(
        'ISBN',
        validators=[
            Optional(),
            Length(max=20, message='ISBN deve ter no máximo 20 caracteres')
        ],
        render_kw={'placeholder': 'Ex: 978-85-123-4567-8'}
    )
    
    authors_input = StringField(
        'Adicionar Autor',
        validators=[Optional()],
        render_kw={
            'placeholder': 'Digite o nome do autor...',
            'class': 'form-control author-autocomplete',
            'autocomplete': 'off'
        }
    )
    
    authors_selected = HiddenField(
        'Autores Selecionados',
        validators=[DataRequired(message='Selecione pelo menos um autor')]
    )
    
    publisher_id = SelectField(
        'Editora',
        validators=[DataRequired(message='Selecione uma editora')],
        coerce=str,
        render_kw={'class': 'form-control'}
    )
    
    submit = SubmitField('Salvar')
    
    def validate_isbn(self, field):
        """Custom validation for ISBN format."""
        if field.data:
            # Remove hyphens and spaces for validation
            isbn = re.sub(r'[-\s]', '', field.data)
            
            # Check if it's all digits
            if not isbn.isdigit():
                raise ValidationError('ISBN deve conter apenas números, hífens e espaços')
            
            # Check length for ISBN-10 or ISBN-13
            if len(isbn) not in [10, 13]:
                raise ValidationError('ISBN deve ter 10 ou 13 dígitos')
            
            # Basic ISBN-13 validation (starts with 978 or 979)
            if len(isbn) == 13 and not isbn.startswith(('978', '979')):
                raise ValidationError('ISBN-13 deve começar com 978 ou 979')
    
    def validate_authors_selected(self, field):
        """Custom validation for selected authors."""
        if not field.data or field.data.strip() == '':
            raise ValidationError('Selecione pelo menos um autor')
        
        # Check if the data is valid JSON format (list of author IDs)
        try:
            import json
            authors_list = json.loads(field.data)
            if not isinstance(authors_list, list) or len(authors_list) == 0:
                raise ValidationError('Selecione pelo menos um autor')
        except (json.JSONDecodeError, ValueError):
            raise ValidationError('Dados de autores inválidos')
    
    def get_selected_authors(self):
        """Helper method to get the list of selected author IDs."""
        if self.authors_selected.data:
            try:
                import json
                return json.loads(self.authors_selected.data)
            except (json.JSONDecodeError, ValueError):
                return []
        return []