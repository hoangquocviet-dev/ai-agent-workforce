# API Naming Convention Auditor

Automated AST-based static analysis tool for checking API endpoint naming consistency in Python codebases.

## Features
- Enforces strict snake_case naming for API endpoint helper functions.
- Detects mixed-case or malformed route handler names.
- Zero external dependencies; uses only the standard library `ast` parser.
