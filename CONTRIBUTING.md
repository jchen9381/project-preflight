# Contributing

Report a failed behavior with the client/model, skill version, sanitized prompt, comparable source context, observed outcome and expected outcome. Do not post private records, credentials or third-party full-text content.

For a change: add or update an evaluation fixture, reproduce the failure, modify the smallest relevant guidance, run the gate tests, and document limits. Changes should preserve evidence traceability, user scope, access rules and a clear distinction between planning and verification. Submit a PR for review. Do not claim external model tests unless they ran.

## Release policy
- Patch: fix guidance or validator issues.
- Minor: new domain coverage or backward-compatible report features.
- Major: incompatible format or core workflow changes.
- Update SKILL.md metadata and CHANGELOG together. Test before tagging.
