# PRP Framework - Enhanced for Production AI Engineering

> **Enhanced Version**: This repository builds on [Rasmus Widing (@Wirasm)](https://github.com/Wirasm)'s PRP methodology with production-ready enhancements including specialized workflows, expanded templates, and comprehensive Claude Code integration.

## What is PRP?

**Product Requirement Prompt (PRP)** = PRD + curated codebase intelligence + agent runbook

A PRP supplies an AI coding agent with everything needed to deliver production-ready code on the first pass—no more, no less.

### Core Innovation

Traditional PRDs clarify **what** and **why**, but avoid **how**. PRPs add three AI-critical layers:
- **Context**: Precise file paths, library versions, code examples
- **Implementation Blueprint**: Explicit build strategy with architectural patterns
- **Validation Gates**: Executable tests, lints, and quality checks

---

# PRP (Product Requirement prompts)

- A collection of prompts i use in my every day work

## Video Walkthrough

👉 https://www.youtube.com/watch?v=KVOZ9s1S9Gk&lc=UgzfwxvFjo6pKEyPo1R4AaABAg

### ☕ Support This Work

**Found value in these resources?**

👉 **Buy me a coffee:** https://coff.ee/wirasm

I spent a considerable amount of time creating these resources and prompts. If you find value in this project, please consider buying me a coffee to support my work.

That will help me maintain and improve the resources available for free

---

### 🎯 Transform Your Team with AI Engineering Workshops

**Ready to move beyond toy demos to production-ready AI systems?**

👉 **Book a workshop:** https://www.rasmuswiding.com/

✅ **What you'll get:**

- Put your team on a path to become AI power users
- Learn the exact PRP methodology used by top engineering teams
- Hands-on training with Claude Code, PRPs, and real codebases
- From beginner to advanced AI engineering workshops for teams and individuals

💡 **Perfect for:** Engineering teams, Product teams, and developers who want AI that actually works in production

Let's talk!
Contact me directly at rasmus@widinglabs.com

# AI Engineering Resources for Claude Code

A comprehensive library of assets and context engineering for Agentic Engineering, optimized for Claude Code. This repository provides the Product Requirement Prompt (PRP) methodology, pre-configured commands, and extensive documentation to enable AI-assisted development that delivers production-ready code on the first pass.

## What is PRP?

Product Requirement Prompt (PRP)

## In short

A PRP is PRD + curated codebase intelligence + agent/runbook—the minimum viable packet an AI needs to plausibly ship production-ready code on the first pass.

Product Requirement Prompt (PRP) is a structured prompt methodology first established in summer 2024 with context engineering at heart. A PRP supplies an AI coding agent with everything it needs to deliver a vertical slice of working software—no more, no less.

### How PRP Differs from Traditional PRD

A traditional PRD clarifies what the product must do and why customers need it, but deliberately avoids how it will be built.

A PRP keeps the goal and justification sections of a PRD yet adds three AI-critical layers:

### Context

Precise file paths and content, library versions and library context, code snippets examples. LLMs generate higher-quality code when given direct, in-prompt references instead of broad descriptions. Usage of a ai_docs/ directory to pipe in library and other docs.

## Getting Started

### Option 1: Clone and Customize

1. **Clone this repository**:
   ```bash
   git clone https://github.com/your-username/PRPs-agentic-eng.git
   cd PRPs-agentic-eng
   ```

2. **Copy to your project** (recommended structure):
   ```bash
   # Copy Claude commands
   cp -r .claude/commands /path/to/your/project/.claude/
   
   # Copy PRP framework
   cp -r PRPs /path/to/your/project/
   
   # Copy examples and validation patterns
   cp -r examples /path/to/your/project/
   cp -r validation /path/to/your/project/
   
   # Copy project template files
   cp CLAUDE.md /path/to/your/project/
   ```

3. **Initialize Python environment** (if Python project):
   ```bash
   cd /path/to/your/project
   uv venv
   uv sync
   ```

### Option 2: Start New Project from Template

1. **Clone this repository**:

   ```bash
   git clone https://github.com/Wirasm/PRPs-agentic-eng.git
   cd PRPs-agentic-eng
   ```

2. **Create your project structure**:

   ```bash
   # Example for a Python project
   mkdir -p src/tests
   touch src/__init__.py
   touch pyproject.toml
   touch CLAUDE.md
   ```

3. **Initialize with UV** (for Python projects):
   ```bash
   uv venv
   uv sync
   ```

## Using Claude Commands

The `.claude/commands/` directory contains 25+ organized commands that appear as slash commands in Claude Code.

### Available Commands by Category

#### 🎯 PRP Commands (`prp-commands/`)
- `/prp-base-create` - Generate comprehensive PRPs with research
- `/prp-base-execute` - Execute PRPs against codebase  
- `/prp-planning-create` - Create planning documents with diagrams
- `/prp-spec-create` - Advanced specification creation
- `/prp-spec-execute` - Execute specifications
- `/prp-story-create` - Story-driven PRP workflow
- `/prp-task-create` - Task-oriented PRP creation
- `/prp-task-execute` - Execute task PRPs
- `/prp-poc-create-parallel` - Parallel POC creation
- `/task-list-init` - Initialize task management

#### 🔧 Development (`development/`)
- `/prime-core` - Prime Claude with project context
- `/onboarding` - Onboarding process for new team members
- `/debug-RCA` - Root cause analysis debugging
- `/smart-commit` - Intelligent commit creation
- `/create-pr` - Create pull requests
- `/new-dev-branch` - Create development branches

#### 📊 Code Quality (`code-quality/`)
- `/review-general` - General code review
- `/review-staged-unstaged` - Review git changes using PRP methodology
- `/refactor-simple` - Simple refactoring tasks

#### 🚀 Rapid Development (`rapid-development/`)
- `/experimental` - Experimental development patterns

#### ⚡ Git Operations (`git-operations/`)
- `/conflict-resolution` - Smart conflict resolution
- `/branch-management` - Advanced branch operations

#### 📘 TypeScript Specific (`typescript/`)
- `/TS-review-general` - TypeScript code review
- `/TS-create-base-prp` - TypeScript PRP creation
- `/TS-execute-base-prp` - Execute TypeScript PRPs

### How to Use Commands

1. **In Claude Code**, type `/` to see available commands
2. **Select a command** and provide arguments when prompted
3. **Example usage**:
   ```
   /create-base-prp user authentication system with OAuth2
   ```

## Using PRPs

### Creating a PRP

1. **Use appropriate template** from `PRPs/templates/`:
   ```bash
   # Base PRP template
   cp PRPs/templates/prp_base.md PRPs/my-feature.md
   
   # Task-oriented template  
   cp PRPs/templates/prp_task.md PRPs/my-task.md
   
   # Story workflow template
   cp PRPs/templates/prp_story_task.md PRPs/my-story.md
   
   # React POC template
   cp PRPs/templates/prp_poc_react.md PRPs/my-react-poc.md
   ```

2. **Fill in the sections**:
   - **Goal**: What needs to be built
   - **Why**: Business value and user impact  
   - **All Needed Context**: Documentation, code examples, gotchas
   - **Implementation Blueprint**: Tasks and pseudocode
   - **Validation Loop**: Executable tests and quality gates

3. **Or use Claude commands**:
   ```
   /prp-base-create implement user authentication with JWT tokens
   /prp-story-create user login flow with OAuth integration
   /prp-task-create add rate limiting to API endpoints
   ```

### Executing a PRP

1. **Using the runner script**:
   ```bash
   # Interactive mode (recommended for development)
   uv run PRPs/scripts/prp_runner.py --prp my-feature --interactive

   # Headless mode (for CI/CD)
   uv run PRPs/scripts/prp_runner.py --prp my-feature --output-format json

   # Streaming JSON (for real-time monitoring) 
   uv run PRPs/scripts/prp_runner.py --prp my-feature --output-format stream-json
   ```

2. **Using Claude commands**:
   ```
   /prp-base-execute PRPs/my-feature.md
   /prp-task-execute PRPs/my-task.md
   /prp-spec-execute PRPs/my-spec.md
   ```

### PRP Best Practices

1. **Context is King**: Include ALL necessary documentation, examples, and caveats
2. **Validation Loops**: Provide executable tests/lints the AI can run and fix
3. **Information Dense**: Use keywords and patterns from the codebase
4. **Progressive Success**: Start simple, validate, then enhance

### Example PRP Structure

```markdown
## Goal

Implement user authentication with JWT tokens

## Why

- Enable secure user sessions
- Support API authentication
- Replace basic auth with industry standard

## What

JWT-based authentication system with login, logout, and token refresh

### Success Criteria

- [ ] Users can login with email/password
- [ ] JWT tokens expire after 24 hours
- [ ] Refresh tokens work correctly
- [ ] All endpoints properly secured

## All Needed Context

### Documentation & References

- url: https://jwt.io/introduction/
  why: JWT structure and best practices

- file: src/auth/basic_auth.py
  why: Current auth pattern to replace

- doc: https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
  section: OAuth2 with Password and JWT

### Known Gotchas

# CRITICAL: Use RS256 algorithm for production

# CRITICAL: Store refresh tokens in httpOnly cookies

# CRITICAL: Implement token blacklist for logout

## Implementation Blueprint

[... detailed implementation plan ...]

## Validation Loop

### Level 1: Syntax & Style

ruff check src/ --fix
mypy src/

### Level 2: Unit Tests

uv run pytest tests/test_auth.py -v

### Level 3: Integration Test

curl -X POST http://localhost:8000/auth/login \
 -H "Content-Type: application/json" \
 -d '{"email": "test@example.com", "password": "testpass"}'
```

## Current Repository Structure

```
PRPs-agentic-eng/
|
|-- .claude/
|   |-- commands/                   # 25+ organized Claude Code commands
|   |   |-- prp-commands/          # PRP creation and execution (10+ commands)
|   |   |-- development/           # Core development utilities (6 commands)
|   |   |-- code-quality/          # Review and refactoring (3 commands)
|   |   |-- git-operations/        # Smart git operations (2 commands)
|   |   |-- rapid-development/     # Experimental patterns (1 command)
|   |   `-- typescript/            # TypeScript-specific commands (4 commands)
|   `-- settings.local.json        # Tool permissions configuration
|
|-- PRPs/                          # PRP Framework Core
|   |-- templates/                 # 7 specialized PRP templates
|   |   |-- prp_base.md           # Comprehensive base template
|   |   |-- prp_task.md           # Task-oriented template
|   |   |-- prp_story_task.md     # Story workflow template
|   |   |-- prp_poc_react.md      # React POC template
|   |   |-- prp_base_typescript.md # TypeScript template
|   |   |-- prp_planning.md       # Planning with diagrams
|   |   `-- prp_spec.md           # Specification template
|   |-- scripts/
|   |   `-- prp_runner.py          # PRP execution engine
|   |-- ai_docs/                   # Curated Claude Code documentation
|   |   |-- cc_*.md               # Core Claude Code docs
|   |   |-- getting_started.md    # Onboarding guide
|   |   |-- subagents.md          # Specialized agent patterns
|   |   `-- hooks.md              # Hook system documentation
|   |-- README.md                  # PRP methodology explanation
|   |-- STORY_WORKFLOW_GUIDE.md    # Story-driven development guide
|   `-- example-from-workshop-*.md # Real-world examples
|
|-- examples/                      # Reference implementations
|   |-- mvp-products/              # Complete product examples
|   |-- feature-additions/         # Feature implementation patterns
|   `-- ai-agents/                 # AI agent architectures
|
|-- validation/                    # Quality assurance patterns
|   |-- linting/                   # Code quality configurations
|   |-- pytest/                    # Testing patterns and fixtures
|   `-- ci-cd/                     # CI/CD workflow templates
|
|-- claude_md_files/               # Framework-specific CLAUDE.md examples
|-- CLAUDE.md                      # Project guidelines for Claude Code
|-- pyproject.toml                 # Python package configuration
`-- README.md                      # This comprehensive guide
```

## Setting Up CLAUDE.md

Create a `CLAUDE.md` file in your project root with:

1. **Core Principles**: KISS, YAGNI, etc.
2. **Code Structure**: File size limits, function length
3. **Architecture**: How your project is organized
4. **Testing**: Test patterns and requirements
5. **Style Conventions**: Language-specific guidelines
6. **Development Commands**: How to run tests, lint, etc.

See the example CLAUDE.md in this repository for a comprehensive template.

## Advanced Usage

### Story Workflow for Complex Features

Use the new Story PRP workflow for complex, multi-step implementations:

```bash
# Create story-driven PRP
/prp-story-create user authentication system with social login

# This generates multiple coordinated tasks:
# - Task 1: Database schema and models
# - Task 2: OAuth integration  
# - Task 3: Frontend login components
# - Task 4: Security middleware
# - Task 5: Testing and validation
```

### Parallel Development with Specialized Agents

Use specialized commands for concurrent development:

```bash
# Use rapid development commands
/prp-poc-create-parallel frontend backend

# Execute multiple PRPs simultaneously
/prp-task-execute auth-backend.md &
/prp-task-execute auth-frontend.md &
```

### Running Multiple Claude Sessions

Use Git worktrees for parallel development:

```bash
git worktree add -b feature-auth ../project-auth
git worktree add -b feature-api ../project-api

# Run Claude in each worktree
cd ../project-auth && claude
cd ../project-api && claude
```

### CI/CD Integration

Use the PRP runner in headless mode:

```yaml
# GitHub Actions example
- name: Execute PRP
  run: |
    uv run PRPs/scripts/prp_runner.py \
      --prp implement-feature \
      --output-format json > result.json

# Use validation patterns
- name: Quality Gates
  run: |
    # From validation/ci-cd/github-actions.yml
    ruff check --fix
    mypy src/
    uv run pytest tests/ -v
```

### Custom Commands

Create your own commands in `.claude/commands/`:

```markdown
# .claude/commands/my-command.md

# My Custom Command

Do something specific to my project.

## Arguments: $ARGUMENTS

[Your command implementation]
```

## Resources Included

### 📚 Documentation (`PRPs/ai_docs/`)

- `getting_started.md` - Claude Code quickstart guide
- `cc_*.md` - Comprehensive Claude Code documentation suite
- `subagents.md` - Specialized agent patterns and workflows
- `hooks.md` - Hook system for advanced automation
- `cc_mcp.md` - MCP (Model Context Protocol) integration
- `cc_containers.md` - Container and deployment patterns
- `cc_monitoring.md` - Monitoring and observability

### 📝 Templates (`PRPs/templates/`)

- `prp_base.md` - Comprehensive base PRP template with validation loops
- `prp_task.md` - Task-oriented implementation template
- `prp_story_task.md` - Story-driven development workflow
- `prp_poc_react.md` - React POC rapid prototyping
- `prp_base_typescript.md` - TypeScript-specific template
- `prp_planning.md` - Planning template with diagram generation
- `prp_spec.md` - Technical specification template

### 🔍 Example PRPs

- `example-from-workshop-mcp-crawl4ai-refactor-1.md` - Real-world MCP refactoring
- `pydantic-ai-prp-creation-agent-parallel.md` - Parallel AI agent creation

### 🚀 Examples Library (`examples/`)

#### MVP Products (`examples/mvp-products/`)
- Complete CLI tools with argument parsing
- Basic web applications with FastAPI
- Simple APIs with authentication

#### Feature Additions (`examples/feature-additions/`) 
- API integrations and external service connections
- Database additions with migrations
- Authentication and authorization flows

#### AI Agents (`examples/ai-agents/`)
- Pydantic AI patterns and tool integration
- Multi-agent systems and coordination
- Context management and memory patterns

### ✅ Validation Patterns (`validation/`)

#### Testing (`validation/pytest/`)
- pytest patterns, fixtures, and configurations
- Async testing strategies
- Mocking and test isolation techniques

#### Code Quality (`validation/linting/`) 
- ruff, black, mypy configurations optimized for AI-generated code
- Pre-commit hooks and quality gates
- Style guide enforcement

#### CI/CD (`validation/ci-cd/`)
- GitHub Actions workflows for PRP execution
- Quality gates and deployment pipelines
- Automated testing and validation patterns

## License

MIT License

## Support

I spent a considerable amount of time creating these resources and prompts. If you find value in this project, please consider buying me a coffee to support my work.

👉 **Buy me a coffee:** https://coff.ee/wirasm

---

Remember: The goal is one-pass implementation success through comprehensive context. Happy coding with Claude Code!
