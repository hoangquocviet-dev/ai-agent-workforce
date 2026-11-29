# Abstract Syntax Tree Magic Method Mutator

An automated Clean Code Reviewer skill designed to audit Python codebases for structural and performance anti-patterns specifically hidden inside Python magic (dunder) methods.

## Features
- AST-based verification of equality and hashing symmetry contracts.
- Identification of anti-pattern I/O calls inside initializers (`__init__`).
- Zero-dependency execution standard library compatibility.
