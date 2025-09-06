---
name: "Initialize PRP Framework"
description: "Initialize PRP framework in target project with automatic analysis and setup"
Usage: /init-prp <target-directory>
Example: /init-prp /path/to/target-project
---

# Initialize PRP Framework

## Target Directory: $ARGUMENTS

Initialize the PRP (Product Requirements Prompt) framework in the specified target project by analyzing the project structure and creating all necessary directories, files, and configurations.

## Analysis Process

1. **Framework Access**
    - Use Read tool to access ~/git/PRPs-agentic-eng/ framework files
    - Copy relevant templates and configurations from absolute path ~/git/PRPs-agentic-eng/
    - Reference examples and validation patterns from framework

2. **Project Analysis**
    - Detect project type (Python/TypeScript/Generic)
    - Identify frameworks and dependencies (FastAPI, React, Pydantic AI, etc.)
    - Analyze existing code structure and patterns
    - Determine testing frameworks and conventions
    - Check for existing `.claude/` directory

3. **Framework Setup**
    - Create complete `.claude/commands/` directory structure
    - Copy essential PRP commands from Wirasm framework
    - Set up `PRPs/` directory with appropriate templates
    - Generate project-specific `CLAUDE.md` based on analysis
    - Create `examples/` directory with relevant patterns
    - Set up `validation/` with appropriate testing patterns

## Directory Structure Created

```
📦 target-project/
├── 📂 .claude/
│   ├── 🎯 settings.local.json
│   └── 📂 commands/
│       ├── 📂 prp-commands/
│       │   ├── 🎯 prp-base-create.md
│       │   ├── 🎯 prp-base-execute.md
│       │   ├── 🎯 prp-spec-create.md
│       │   ├── 🎯 prp-spec-execute.md
│       │   └── 🎯 [other relevant PRP commands]
│       ├── 📂 code-quality/
│       ├── 📂 development/
│       └── 📂 git-operations/
├── 📂 PRPs/
│   ├── 📂 templates/
│   │   └── 🎯 prp-template.md
│   └── 🎯 INITIAL_EXAMPLE.md
├── 📂 examples/
│   ├── 📂 mvp-products/ (if applicable)
│   ├── 📂 feature-additions/ (if applicable)
│   └── 📂 ai-agents/ (if applicable)
├── 📂 validation/
│   ├── 📂 pytest/ (for Python projects)
│   ├── 📂 linting/
│   └── 📂 ci-cd/
└── 🎯 CLAUDE.md (project-specific)
```

## Command Categories Installed

Based on project analysis, installs relevant command categories:

- **Core PRP Commands**: prp-base-create, prp-base-execute, prp-spec-create, prp-spec-execute
- **Development Commands**: As needed for project type
- **Code Quality Commands**: Appropriate linting and review commands
- **Git Operations**: For version control integration
- **Specialized Commands**: TypeScript, Python, or framework-specific as detected

## Features Created

- **Project Analysis**: Automatic detection of project type, frameworks, and patterns
- **Customized CLAUDE.md**: Project-specific rules and conventions based on detected patterns
- **Command Templates**: PRP commands tailored to the project's architecture and needs
- **Example Patterns**: Ready-to-use code examples relevant to project type
- **Validation Framework**: Testing patterns and quality gates appropriate for the stack
- **Template System**: PRP templates customized for the project's complexity level

## Usage Instructions

After initialization, users can:

1. **Create Initial Requirements**: Write feature requirements in `PRPs/INITIAL.md`
2. **Generate Base PRP**: Use `/prp-base-create PRPs/INITIAL.md`
3. **Execute PRP**: Use `/prp-base-execute PRPs/generated-prp.md`
4. **Leverage Examples**: Reference patterns in `examples/` directory
5. **Use Quality Gates**: Apply validation patterns from `validation/`

## Progressive Success Workflow

Following Wirasm's methodology:

1. **Start Simple**: Create basic PRP with core functionality
2. **Validate Early**: Use validation patterns to ensure quality
3. **Iterate Progressively**: Add complexity through additional PRPs
4. **Reference Examples**: Use patterns from examples directory
5. **Maintain Quality**: Apply consistent validation throughout

## Quality Assurance

- Validates target directory exists and is accessible
- Analyzes project structure thoroughly before setup
- Creates consistent, project-specific configurations
- Preserves existing files and directories
- Provides comprehensive feedback and next steps
- Includes error handling and rollback capabilities

## Integration Notes

- Works seamlessly with existing PRP framework
- Respects existing `.claude/` configurations if present
- Can be run multiple times to update framework
- Preserves project-specific customizations
- Compatible with global coaching approach configurations