---
inclusion: always
---

# Commit Message Guidelines

Follow conventional commit format for all commits. This ensures consistent version control history and enables automated tooling.

## Required Format
- Structure: `type(scope): description`
- Subject line: Maximum 50 characters
- Mood: Imperative ("Add" not "Added" or "Adding")
- Case: Lowercase type and scope, sentence case description

## Commit Types (Required)
- `feat`: New functionality or features
- `fix`: Bug fixes and error corrections
- `docs`: Documentation updates only
- `style`: Code formatting, whitespace, semicolons (no logic changes)
- `refactor`: Code restructuring without behavior changes
- `perf`: Performance optimizations
- `test`: Test additions, updates, or fixes
- `chore`: Maintenance, dependencies, build tools
- `ci`: CI/CD configuration changes

## Scope Usage
- Include scope for component-specific changes: `feat(auth):`, `fix(ui):`
- Common scopes: `api`, `ui`, `auth`, `db`, `config`, `build`, `deploy`
- Omit scope only for project-wide changes

## Body Guidelines
- Add body for complex changes requiring explanation
- Separate from subject with blank line
- Use bullet points for multiple items
- Focus on what and why, not implementation details

## AI Assistant Instructions
When creating commits:
1. Always use conventional commit format
2. Choose the most specific applicable type
3. Include scope when changes affect specific components
4. Keep descriptions concise but descriptive
5. Add body only when additional context is necessary