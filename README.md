# One-Shot TypeScript Prompt Formula

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in one shot.

`main.py` (stdlib only) writes the formula to `/output/entry.txt` (626 characters).

The formula covers: role + placeholders for app/stack/features, non-negotiable rules
(strict mode, no `any`, no unchecked `as`, Result-style error handling), tests-first,
a build + lint + test gate, and a verification loop that requires passing output as
proof before the app may be called shipped.

Entry for the make.fun bounty "One-Shot TypeScript Prompt Formula".
