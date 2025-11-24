---
inclusion: fileMatch
fileMatchPattern: ['**/*test*.py', '**/test_*.py', '**/tests/**/*.py']
---

# Unit Testing Guidelines

Use pytest as the primary testing framework for all Python code. Follow these conventions for consistent, maintainable tests.

## Test Structure
- Place tests in `tests/` directory or alongside source files with `test_` prefix
- Mirror source code directory structure in test directories
- One test file per source module: `module.py` → `test_module.py`

## Naming Conventions
- Test functions: `test_function_name_scenario()`
- Test classes: `TestClassName`
- Test files: `test_module_name.py`
- Use descriptive names that explain what is being tested

## Test Organization
```python
# Arrange - Set up test data and conditions
# Act - Execute the code being tested  
# Assert - Verify the expected outcome
```

## Required Practices
- Each test should test one specific behavior
- Use pytest fixtures for shared setup/teardown
- Include both positive and negative test cases
- Test edge cases and error conditions
- Use parametrized tests for multiple input scenarios

## Assertions
- Use pytest's built-in assertions: `assert condition`
- Prefer specific assertions: `pytest.raises()` for exceptions
- Include descriptive failure messages when helpful

## AI Assistant Instructions
When creating tests:
1. Generate comprehensive test coverage for new functions/classes
2. Follow the Arrange-Act-Assert pattern
3. Create both happy path and error case tests
4. Use meaningful test names that describe the scenario
5. Leverage pytest fixtures for common setup
6. Include parametrized tests for multiple input variations
7. Ensure tests are isolated and can run independently