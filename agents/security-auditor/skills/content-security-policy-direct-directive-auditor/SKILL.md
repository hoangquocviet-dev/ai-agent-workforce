---
name: content-security-policy-direct-directive-auditor
description: Scans Content Security Policy (CSP) strings and configurations for unsafe inline directives, missing fallback protections, and wildcard script sources.
agent: security-auditor
version: 1.0.0
---

# Content Security Policy Directive Auditor

## Overview
This skill provides deep static analysis of HTTP Content Security Policy (CSP) strings. It detects overly permissive wildcard allocations (`*`), dangerous inline script execution allowances (`unsafe-eval`, `unsafe-inline`), and missing critical directives (such as `default-src` and `object-src`).

## Features
- Detects wildcard domains in source lists.
- Flags insecure `unsafe-inline` and `unsafe-eval` usage.
- Validates presence of fundamental fallback directives.
- Emits structured JSON findings with severity ratings.

## Usage Guideline
Pass the CSP configuration dictionary or header string through the analyzer workflow to ensure strict browser enforcement headers are maintained.
