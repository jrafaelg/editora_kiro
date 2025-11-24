"""
Author forms for the Book Organizer application.
"""
from flask_wtf import FlaskForm
from wtforms import StringField, DateField, EmailField, URLField, SubmitField
from wtforms.validators import DataRequired, Length, Email, URL, Optional, ValidationError
from datetime import date


class AuthorForm(FlaskForm):
    """
    Form for creating and editing author records.
    
    Fields:
        name: Author's full name (required, 1-100 characters)
        date_of_birth: Author's birth date (optional)
        email: Contact email address (optional, valid email format)
        website: Personal/professional website URL (optional, valid URL format)
    """
    
    name = StringField(
        'Nome',
        validators=[
            DataRequired(message='Nome é obrigatório'),
            Length(min=1, max=100, message='Nome deve ter entre 1 e 100 caracteres')
        ],
        render_kw={'placeholder': 'Digite o nome completo do autor'}
    )
    
    date_of_birth = DateField(
        'Data de Nascimento',
        validators=[Optional()],
        render_kw={'placeholder': 'dd/mm/aaaa'}
    )
    
    email = EmailField(
        'Email',
        validators=[
            Optional(),
            Email(message='Digite um email válido'),
            Length(max=120, message='Email deve ter no máximo 120 caracteres')
        ],
        render_kw={'placeholder': 'autor@exemplo.com'}
    )
    
    website = URLField(
        'Website',
        validators=[
            Optional(),
            URL(message='Digite uma URL válida'),
            Length(max=200, message='URL deve ter no máximo 200 caracteres')
        ],
        render_kw={'placeholder': 'https://www.exemplo.com'}
    )
    
    submit = SubmitField('Salvar')
    
    def validate_date_of_birth(self, field):
        """Custom validation for date of birth."""
        if field.data and field.data > date.today():
            raise ValidationError('Data de nascimento não pode ser no futuro')