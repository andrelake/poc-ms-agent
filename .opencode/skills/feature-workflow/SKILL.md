---
name: feature-workflow
description: |
  Step-by-step feature development workflow for Composition Support. Use when:
  - Starting a new feature implementation
  - Need structured approach to feature development
  - User says "implement feature X" or "build X"
license: MIT
compatibility: opencode
metadata:
  audience: devs
  scope: repo
---

# Feature Development Workflow

Structured workflow for implementing new features in Composition Support Dashboard.

## When to Use

- User requests "implement [feature]"
- Starting a new feature after planning
- Need step-by-step guidance for feature development
- Want to ensure proper review and testing

---

## Workflow Overview

```
Phase 1: Understand ──► Phase 2: Design ──► Phase 3: Implement ──► Phase 4: Verify
     │                      │                    │                     │
     ▼                      ▼                    ▼                     ▼
  Analyze               Plan & Spec           Code & Test           Review
  request               (optional)                                  (mandatory)
```

---

## Phase 1: Understand

### 1.1 Clarify Requirements

Ask user if not specified:

| Question | Why |
|----------|-----|
| What's the user value? | Ensures we build the right thing |
| Which tier? (free/pro) | Affects feature gating |
| Any mockups/specs? | Reduces ambiguity |
| Timeline? | Affects scope decisions |

### 1.2 Check Existing Code

```
1. Search for similar features: grep, glob
2. Check AGENTS.md for architecture patterns
3. Check project-context skill for domain knowledge
4. Identify affected components
```

### 1.3 Decide: Simple vs Complex

| Simple Feature | Complex Feature |
|----------------|-----------------|
| Single component | Multiple components |
| No new state | New store slices |
| No API changes | New data flows |
| < 1 day work | > 1 day work |

**Simple**: Proceed directly to implementation  
**Complex**: Recommend specialist consultation

### 1.4 Specialist Consultation (Complex)

For complex features, recommend:

```
"For this feature, I recommend consulting the squad:

1. @SeniorMusicProductOwner - Define user stories and acceptance criteria
2. @SeniorMusicUXDesigner - Design user flow and interaction model
3. @SeniorTaskPlanner - Break into atomic tasks

Should I proceed with a simpler approach, or would you like to consult specialists first?"
```

---

## Phase 2: Design

### 2.1 Architecture Decision

Document before coding:

```
## Feature: [Name]

### Components
- [ComponentA] - [purpose]
- [ComponentB] - [purpose]

### State Changes
- Store: [useAppStore/useUserStore]
- New state: [stateName]
- Actions: [actionName]

### Data Flow
[User action] → [Store action] → [Engine call] → [UI update]

### Files to Modify
- src/path/file1.tsx
- src/path/file2.ts

### Files to Create
- src/path/newFile.tsx
```

### 2.2 UI/UX Considerations

| Aspect | Checklist |
|--------|-----------|
| Responsive | Works on mobile (375px) to desktop (1920px) |
| Accessibility | Focus states, ARIA labels, keyboard nav |
| i18n | Add keys to all 3 locales (en, pt-br, es) |
| Theme | Use theme colors, not hardcoded values |
| Premium | Gated behind userTier check if applicable |

### 2.3 Music Theory Integration

If feature involves music theory:

```
1. Check src/lib/music-theory/types.ts for existing types
2. Check engine.ts for existing functions
3. Add to HarmonyResult if needed
4. Ensure correct enharmonic handling (C# vs Db)
```

---

## Phase 3: Implement

### 3.1 Implementation Order

```
1. Types (types.ts)
2. Constants (constants.ts) 
3. Engine logic (engine.ts)
4. Store actions (store/*.ts)
5. Components (components/*)
6. i18n keys (locales/*.json)
7. Integration (pages/*)
```

### 3.2 Component Template

```typescript
import { useTranslation } from 'react-i18next';
import styled from 'styled-components';
import { useAppStore } from '@/store/useAppStore';

interface FeatureNameProps {
  // props
}

export function FeatureName({ }: FeatureNameProps) {
  const { t } = useTranslation();
  const { currentKey, harmonyResult } = useAppStore();

  return (
    <Container>
      {/* content */}
    </Container>
  );
}

const Container = styled.div`
  background: ${({ theme }) => theme.colors.background};
  padding: ${({ theme }) => theme.spacing.md};
`;
```

### 3.3 Store Integration Pattern

```typescript
// In store file
interface AppState {
  // existing
  newFeatureState: NewFeatureType;
}

// Add action
setNewFeature: (value: NewFeatureType) => set({ newFeatureState: value }),
```

### 3.4 Premium Feature Pattern

```typescript
import { useAppStore } from '@/store/useAppStore';

export function PremiumFeature() {
  const { userTier } = useAppStore();
  
  if (userTier !== 'pro') {
    return <PremiumPlaceholder featureName="Feature Name" />;
  }
  
  return <ActualFeature />;
}
```

### 3.5 i18n Pattern

```typescript
// Usage
const { t } = useTranslation();
return <h2>{t('feature.element.label')}</h2>;

// Add to all locale files
// en.json
{
  "feature": {
    "element": {
      "label": "English Label"
    }
  }
}

// pt-br.json
{
  "feature": {
    "element": {
      "label": "Rótulo em Português"
    }
  }
}

// es.json
{
  "feature": {
    "element": {
      "label": "Etiqueta en Español"
    }
  }
}
```

---

## Phase 4: Verify

### 4.1 Self-Check Before Code Review

```markdown
## Implementation Checklist

### Functionality
- [ ] Feature works as specified
- [ ] Edge cases handled
- [ ] Error states handled
- [ ] Loading states handled (if async)

### Code Quality
- [ ] No TypeScript errors
- [ ] No ESLint warnings
- [ ] No hardcoded strings (use i18n)
- [ ] No hardcoded colors (use theme)

### Testing
- [ ] Manual testing in browser
- [ ] Responsive testing (mobile/tablet/desktop)
- [ ] Dark/light theme (if applicable)
- [ ] Premium gating works (if applicable)

### Documentation
- [ ] Component README updated (if significant)
- [ ] AGENTS.md updated (if architectural change)
```

### 4.2 Run Validation

```bash
npm run lint       # ESLint check
npm run build      # TypeScript + build
```

### 4.3 Recommend Code Review

```
Implementation complete. I recommend running a code review:

"@SeniorCodeReviewer please review the implementation of [feature] in:
- src/path/file1.tsx
- src/path/file2.ts

Focus on: [specific concerns if any]"
```

---

## Common Feature Patterns

### New Dashboard Card

```
1. Create src/components/dashboard/NewCard.tsx
2. Read from useAppStore().harmonyResult
3. Add i18n keys to all locales
4. Import in Dashboard.tsx
5. Test responsive behavior
```

### New Store Slice

```
1. Define types in types.ts
2. Add state interface to store
3. Add actions
4. Consider persistence (add to persist array)
5. Update components to use new state
```

### New Route/Page

```
1. Create src/pages/NewPage/
2. Add Route in App.tsx
3. Consider MainLayout wrapper
4. Add navigation if needed
5. Add i18n for page title
```

### Music Theory Extension

```
1. Add types to src/lib/music-theory/types.ts
2. Add constants to constants.ts
3. Implement logic in engine.ts
4. Update HarmonyResult type
5. Add dashboard card to display results
```

---

## Rollback Plan

If implementation goes wrong:

```
1. git status - check what changed
2. git diff - review changes
3. git restore <file> - undo specific files
4. git stash - save work for later
5. Ask user before major reverts
```

---

## Integration with Squad

| Phase | Specialist | When to Invoke |
|-------|------------|----------------|
| Understand | ProductOwner | Scope unclear, user value undefined |
| Design | UXDesigner | Complex UI, accessibility concerns |
| Design | AppDeveloper | Architecture questions |
| Implement | TaskPlanner | Need task breakdown |
| Verify | CodeReviewer | After implementation complete |
