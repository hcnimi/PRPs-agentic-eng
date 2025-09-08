# Examples Library

This directory contains reference patterns for different types of projects that can be used as context when creating and executing PRPs.

## Directory Structure

### `mvp-products/`
Complete examples of simple, focused products - perfect for MVPs and standalone tools:
- CLI applications
- Simple web scrapers
- Basic REST APIs
- Single-purpose utilities

### `feature-additions/`
Patterns for adding features to existing codebases:
- Database integration patterns
- API endpoint additions
- UI component integration
- Authentication flows

### `ai-agents/`
AI agent implementation patterns:
- Pydantic AI agent structures
- Multi-agent systems
- Tool integration patterns
- Provider configurations

## Usage in PRPs

When creating PRPs, reference these examples to provide context:

```markdown
## EXAMPLES
Reference patterns from:
- `examples/ai-agents/basic-chat-agent/` for agent structure
- `examples/mvp-products/cli-tool/` for command-line interface patterns
- `examples/feature-additions/api-integration/` for REST API patterns
```

## Contributing Patterns

Add new examples that follow this structure:
- Complete, working implementation
- Clear documentation
- Testing patterns included
- Follows project conventions

Each example should demonstrate:
1. **Architecture patterns** - How to structure code
2. **Testing approaches** - Unit and integration test patterns
3. **Error handling** - Robust error management
4. **Documentation** - Clear README and docstrings