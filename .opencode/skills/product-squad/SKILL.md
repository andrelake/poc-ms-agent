---
name: product-squad
description: |
  Master orchestration skill for the Composition Support squad. Use when:
  - Starting a new feature or epic
  - Planning product roadmap
  - Making architectural decisions
  - Tasks spanning multiple disciplines (product, UX, engineering)
  - Need to know which specialist to consult
license: MIT
compatibility: opencode
metadata:
  audience: devs
  scope: repo
---

# Product Squad Orchestration

Orchestrates the VS Code Copilot agent squad for Composition Support Dashboard development.

## When to Use

- User asks about feature planning or roadmap
- Task involves multiple disciplines (product + UX + engineering)
- Need specialist perspective on a decision
- Starting a complex feature implementation
- User asks "who should handle this?" or "what's the right approach?"

---

## Available Specialists (VS Code Copilot)

Invoke these in VS Code Copilot Chat with `@AgentName`:

| Specialist | Model | Domain | Use For |
|------------|-------|--------|---------|
| **SeniorMusicProductOwner** | GLM-5 Free | Product | Roadmap, user stories, prioritization, success metrics, scope definition |
| **SeniorMusicUXDesigner** | GLM-5 Free | UX/Design | User flows, wireframes, accessibility, interaction models, keyboard shortcuts |
| **SeniorMusicAppDeveloper** | GLM-5 Free | Engineering | Architecture, implementation, MIDI/audio/notation, performance trade-offs |
| **SeniorTaskPlanner** | GLM-5 Free | Planning | Breaking plans into atomic tasks, developer checklists |
| **SeniorCodeReviewer** | GLM-5 Free | Quality | Post-implementation review, correctness, maintainability |

### SeniorMusicProductOwner

**Location**: `../.github/agents/senior_music_product_owner.agent.md`

**Invoke when**:
- Defining what to build next
- Writing user stories with acceptance criteria
- Prioritizing features (RICE/WSJF)
- Framing problems and outcomes
- Setting success metrics

**Output format**:
- Problem & vision
- Target users
- Success metrics
- Scope (in/out)
- Roadmap (Now/Next/Later)
- Backlog (epics + stories)
- Risks & assumptions

### SeniorMusicUXDesigner

**Location**: `../.github/agents/senior_music_ux_designer.agent.md`

**Invoke when**:
- Designing user flows
- Creating wireframe-level specs
- Defining keyboard shortcuts
- Accessibility decisions
- Interaction model questions

**Output format**:
- Assumptions
- Primary users & JTBD
- Core flows (step-by-step)
- IA / navigation
- Key screens & components
- Edge cases
- Accessibility & shortcuts

### SeniorMusicAppDeveloper

**Location**: `../.github/agents/senior_music_app_developer.agent.md`

**Invoke when**:
- Architecture decisions
- Implementation details
- MIDI/audio/notation questions
- Performance trade-offs
- File format decisions

**Output format**:
- Approach
- Key design decisions
- Implementation plan
- Code changes
- Tests
- Risks / follow-ups

### SeniorTaskPlanner

**Location**: `../.github/agents/task_planner.agent.md`

**Invoke when**:
- Breaking down a plan into tasks
- Creating developer checklists
- Identifying dependencies
- Sequencing work

**Output format**:
- TodoList or Markdown checklist
- Atomic tasks (single coding session)
- File references
- Requirement traceability

### SeniorCodeReviewer

**Location**: `../.github/agents/senior_code_reviewer.agent.md`

**Invoke when**:
- Post-implementation verification
- PR review
- Code quality assessment
- Security review

**Output format**:
- Summary (2 sentences)
- Findings (Critical/Major/Minor/Suggestion)
- Recommendations (prioritized)
- References

---

## Coordination Patterns

### Full Feature Cycle

Use for new features, epics, significant enhancements:

```
1. ProductOwner
   └── Define vision, user stories, acceptance criteria, success metrics
   
2. UXDesigner
   └── User flows, wireframes, interaction specs, accessibility
   
3. TaskPlanner
   └── Atomic implementation checklist
   
4. AppDeveloper
   └── Implement step-by-step
   
5. CodeReviewer (MANDATORY)
   └── Verify correctness, maintainability, tests
```

### Quick Feature Cycle

Use for small features, improvements:

```
1. AppDeveloper
   └── Plan + implement
   
2. CodeReviewer
   └── Verify
```

### Bug Fix Cycle

Use for bug reports, issues:

```
1. AppDeveloper
   └── Diagnose + fix
   
2. CodeReviewer
   └── Verify fix doesn't break other areas
```

### Design Review Cycle

Use for UX/UI decisions:

```
1. UXDesigner
   └── Propose design options
   
2. ProductOwner
   └── Validate against user needs
   
3. AppDeveloper
   └── Assess feasibility
```

---

## Cross-Reference Triggers

When user asks:

| Trigger Phrase | Recommend Specialist |
|----------------|---------------------|
| "What should we build next?" | @SeniorMusicProductOwner |
| "What's the priority?" | @SeniorMusicProductOwner |
| "Write user stories" | @SeniorMusicProductOwner |
| "How should this work?" | @SeniorMusicUXDesigner |
| "Design the flow" | @SeniorMusicUXDesigner |
| "Keyboard shortcuts" | @SeniorMusicUXDesigner |
| "Accessibility" | @SeniorMusicUXDesigner |
| "Implement this" | @SeniorMusicAppDeveloper |
| "Architecture" | @SeniorMusicAppDeveloper |
| "MIDI/audio/notation" | @SeniorMusicAppDeveloper |
| "Break this down" | @SeniorTaskPlanner |
| "Create tasks" | @SeniorTaskPlanner |
| "Review the code" | @SeniorCodeReviewer |
| "Check my implementation" | @SeniorCodeReviewer |

---

## Handoff Protocol

When passing work between specialists:

1. **Summarize previous output** (3-6 bullets)
2. **Include artifacts** (stories, wireframes, specs)
3. **State constraints** (tech stack, deadlines, dependencies)
4. **Define success criteria**

Example handoff ProductOwner → UXDesigner:

```
Handoff to @SeniorMusicUXDesigner:

Context: User wants chord progression suggestions in the dashboard.

Stories:
- As a composer, I want to see chord suggestions based on my current key
- As a composer, I want to hear chord previews before selecting

Constraints:
- Must work with existing HarmonyResult data
- Keyboard-first navigation required
- Mobile responsive

Success criteria:
- Users can preview 3+ chord options
- Selection updates the harmonic field
- No latency perceptible (< 100ms)
```

---

## Orchestration Guidelines

### When to Invoke Specialist

- **Product decisions**: Always recommend ProductOwner for scope, priority, user value
- **UX decisions**: Always recommend UXDesigner for flows, accessibility, interactions
- **Complex implementation**: Recommend AppDeveloper for architecture before coding
- **Any code change**: Always end with CodeReviewer

### When to Handle Locally (OpenCode)

- Simple bug fixes (single file, clear cause)
- Minor UI tweaks (typo, spacing, color)
- Documentation updates
- Configuration changes
- Test additions

### When to Ask User

- Scope unclear
- Multiple valid approaches
- Significant trade-offs
- Breaking changes
- New dependencies

---

## Integration with OpenCode Skills

This skill coordinates with other OpenCode skills:

| Skill | Relationship |
|-------|--------------|
| `project-context` | Provides codebase knowledge for AppDeveloper |
| `feature-workflow` | Detailed feature development steps |
| `bugfix-workflow` | Detailed bug fix steps |
| `refactor` | AppDeveloper may invoke for code improvements |
| `web-design-reviewer` | UXDesigner may invoke for visual review |

---

## GitHub Integration

The squad integrates with GitHub via `.github/workflows/opencode.yml`:

- Trigger: `/oc` or `/opencode` in issue/PR comments
- Models: `opencode/glm-5-free` (main and planning)
- Permissions: read contents, write issues/PRs

For CI-driven workflows, reference this when suggesting GitHub-based collaboration.
