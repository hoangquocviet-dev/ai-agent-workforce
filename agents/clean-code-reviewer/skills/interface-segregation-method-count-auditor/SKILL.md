---
name: interface-segregation-method-count-auditor
description: Audits classes and abstract base classes for Interface Segregation Principle (ISP) violations by counting public methods and enforcing maximum thresholds.
agent: clean-code-reviewer
version: 1.0.0
---

# Interface Segregation Method Count Auditor

## Overview
This skill analyzes Python abstract base classes and service interfaces using AST parsing to detect violations of the Interface Segregation Principle (ISP). Classes exceeding configured public method thresholds are flagged to prevent bloated, monolithic interfaces.

## Usage Guideline
- Set appropriate method count limits based on architectural tiers.
- Focus remediation on classes with low cohesion or mixed responsibilities.
