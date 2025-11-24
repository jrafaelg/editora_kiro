/**
 * Author Autocomplete functionality for Book forms
 * 
 * This script provides typeahead/autocomplete functionality for author selection
 * in book forms, allowing users to search and select multiple authors.
 */

class AuthorAutocomplete {
    constructor(inputSelector, hiddenFieldSelector, containerSelector) {
        this.input = document.querySelector(inputSelector);
        this.hiddenField = document.querySelector(hiddenFieldSelector);
        this.container = document.querySelector(containerSelector);
        this.selectedAuthors = [];
        this.suggestions = [];
        
        if (this.input && this.hiddenField) {
            this.init();
        }
    }
    
    init() {
        // Load existing selected authors if editing
        this.loadExistingAuthors();
        
        // Create suggestions dropdown
        this.createSuggestionsDropdown();
        
        // Create selected authors display area
        this.createSelectedAuthorsArea();
        
        // Bind events
        this.bindEvents();
        
        // Update hidden field
        this.updateHiddenField();
    }
    
    loadExistingAuthors() {
        if (this.hiddenField.value) {
            try {
                this.selectedAuthors = JSON.parse(this.hiddenField.value);
            } catch (e) {
                this.selectedAuthors = [];
            }
        }
    }
    
    createSuggestionsDropdown() {
        this.dropdown = document.createElement('div');
        this.dropdown.className = 'author-suggestions dropdown-menu';
        this.dropdown.style.display = 'none';
        this.input.parentNode.appendChild(this.dropdown);
    }
    
    createSelectedAuthorsArea() {
        this.selectedArea = document.createElement('div');
        this.selectedArea.className = 'selected-authors mt-2';
        this.input.parentNode.appendChild(this.selectedArea);
        this.renderSelectedAuthors();
    }
    
    bindEvents() {
        // Input events
        this.input.addEventListener('input', (e) => {
            this.handleInput(e.target.value);
        });
        
        this.input.addEventListener('focus', () => {
            if (this.input.value.length >= 2) {
                this.showSuggestions();
            }
        });
        
        // Hide dropdown when clicking outside
        document.addEventListener('click', (e) => {
            if (!this.input.contains(e.target) && !this.dropdown.contains(e.target)) {
                this.hideSuggestions();
            }
        });
    }
    
    async handleInput(query) {
        if (query.length < 2) {
            this.hideSuggestions();
            return;
        }
        
        try {
            // Fetch authors from API
            const response = await fetch(`/api/authors/search?q=${encodeURIComponent(query)}`);
            const authors = await response.json();
            
            // Filter out already selected authors
            this.suggestions = authors.filter(author => 
                !this.selectedAuthors.some(selected => selected.id === author.id)
            );
            
            this.renderSuggestions();
            this.showSuggestions();
        } catch (error) {
            console.error('Error fetching authors:', error);
        }
    }
    
    renderSuggestions() {
        this.dropdown.innerHTML = '';
        
        if (this.suggestions.length === 0) {
            const noResults = document.createElement('div');
            noResults.className = 'dropdown-item-text text-muted';
            noResults.textContent = 'Nenhum autor encontrado';
            this.dropdown.appendChild(noResults);
            return;
        }
        
        this.suggestions.forEach(author => {
            const item = document.createElement('a');
            item.className = 'dropdown-item';
            item.href = '#';
            item.textContent = author.name;
            item.addEventListener('click', (e) => {
                e.preventDefault();
                this.selectAuthor(author);
            });
            this.dropdown.appendChild(item);
        });
    }
    
    selectAuthor(author) {
        // Add to selected authors if not already selected
        if (!this.selectedAuthors.some(selected => selected.id === author.id)) {
            this.selectedAuthors.push(author);
            this.renderSelectedAuthors();
            this.updateHiddenField();
        }
        
        // Clear input and hide suggestions
        this.input.value = '';
        this.hideSuggestions();
    }
    
    removeAuthor(authorId) {
        this.selectedAuthors = this.selectedAuthors.filter(author => author.id !== authorId);
        this.renderSelectedAuthors();
        this.updateHiddenField();
    }
    
    renderSelectedAuthors() {
        this.selectedArea.innerHTML = '';
        
        if (this.selectedAuthors.length === 0) {
            const placeholder = document.createElement('div');
            placeholder.className = 'text-muted small';
            placeholder.textContent = 'Nenhum autor selecionado';
            this.selectedArea.appendChild(placeholder);
            return;
        }
        
        const label = document.createElement('div');
        label.className = 'small text-muted mb-1';
        label.textContent = 'Autores selecionados:';
        this.selectedArea.appendChild(label);
        
        const tagsContainer = document.createElement('div');
        tagsContainer.className = 'd-flex flex-wrap gap-1';
        
        this.selectedAuthors.forEach(author => {
            const tag = document.createElement('span');
            tag.className = 'badge bg-primary d-flex align-items-center';
            tag.innerHTML = `
                ${author.name}
                <button type="button" class="btn-close btn-close-white ms-1" 
                        style="font-size: 0.7em;" 
                        onclick="authorAutocomplete.removeAuthor('${author.id}')">
                </button>
            `;
            tagsContainer.appendChild(tag);
        });
        
        this.selectedArea.appendChild(tagsContainer);
    }
    
    updateHiddenField() {
        const authorIds = this.selectedAuthors.map(author => author.id);
        this.hiddenField.value = JSON.stringify(authorIds);
    }
    
    showSuggestions() {
        this.dropdown.style.display = 'block';
    }
    
    hideSuggestions() {
        this.dropdown.style.display = 'none';
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize author autocomplete if the elements exist
    if (document.querySelector('.author-autocomplete')) {
        window.authorAutocomplete = new AuthorAutocomplete(
            '.author-autocomplete',
            'input[name="authors_selected"]',
            '.form-group'
        );
    }
});