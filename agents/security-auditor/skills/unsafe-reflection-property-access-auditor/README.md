# Unsafe Reflection Property Access Auditor

Lightweight Python AST scanner designed to detect dangerous dynamic attribute modifications and internal dunder attribute traversals.

## Features

- Identifies unvalidated `setattr` and `getattr` calls.
- Flags direct traversal of sensitive introspection attributes like `__dict__`, `__globals__`, and `__subclasses__`.
- Zero external dependencies.
