---
name: openapi-semantic-type-drift-detector
description: Detects semantic type mismatches and schema drift between OpenAPI specifications and JSON payload definitions.
agent: qa-tdd-engineer
version: 1.0.0
---

# OpenAPI Semantic Type Drift Detector

## Overview
The **OpenAPI Semantic Type Drift Detector** is an autonomous engineering skill for the `qa-tdd-engineer` agent. It scans API response definitions against expected property constraints to catch breaking changes, subtle type coercions, and drift before runtime integration.

## Core Capabilities
- Schema validation for primitives and collections.
- Detailed mismatch reporting.
- Deterministic AST-compliant evaluation engine.
