# Project Rules

## Commit Signing Requirements

All commits made by AI assistants (including Claude/Cursor AI) must be signed with a clear indication that the commit was made by an AI assistant.

### Required Commit Message Format

When an AI assistant makes commits, the commit message must include:

```
[AI] <commit message>

- Made by: AI Assistant (Claude/Cursor AI)
- Date: <timestamp>
- Reason: <brief explanation of why the AI made the change>
```

### Example

```
[AI] Add Click CLI with dns-operator build command

- Made by: AI Assistant (Claude/Cursor AI)
- Date: 2024-01-15 10:30:00 UTC
- Reason: User requested creation of CLI with subcommands

- Create main CLI module with Click group
- Add dns-operator subcommand group
- Add build command with --tag option
- Update pyproject.toml with CLI entry point
```

### Enforcement

- All AI-generated commits must follow this format
- Human developers should not use the `[AI]` prefix
- This helps maintain clear attribution and traceability of changes
- Violations should be caught in code review process

## Additional Rules

- All code changes must be properly tested
- Documentation must be updated when adding new features
- Follow existing code style and conventions
- Use meaningful commit messages that describe the change and its purpose
