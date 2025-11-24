"""
Publisher forms for the Book Organizer application.
"""
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, URLField, SubmitField
from wtforms.validators import DataRequired, Length, URL, Optional


class PublisherForm(FlaskForm):
    """
    Form for creating and editing publisher records.
    
    Fields:
        name: Publisher name (required, 1-100 characters)
        address: Physical address (optional, text field)
        website: Company website URL (optional, valid URL format)
    """
    
    name = StringField(
        'Nome',
        validators=[
            DataRequired(message='Nome é obrigatório'),
            Length(min=1, max=100, message='Nome deve ter entre 1 e 100 caracteres')
        ],
        render_kw={'placeholder': 'Digite o nome da editora'}
    )
    
    address = TextAreaField(
        'Endereço',
        validators=[Optional()],
        render_kw={
            'placeholder': 'Digite o endereço completo da editora',
            'rows': 3
        }
    )
    
    website = URLField(
        'Website',
        validators=[
            Optional(),
            URL(message='Digite uma URL válida'),
            Length(max=200, message='URL deve ter no máximo 200 caracteres')
        ],
        render_kw={'placeholder': 'https://www.editora.com'}
    )
    
    submit = SubmitField('Salvar')