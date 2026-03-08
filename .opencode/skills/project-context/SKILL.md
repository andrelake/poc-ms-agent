---
name: project-context
description: 'Deep project knowledge for Composition Support Dashboard. Use when you need to understand domain logic, state flow patterns, or where to find specific features. Reduces exploration cost by providing architectural guidance.'
license: MIT
---

# Project Context: Composition Support Dashboard

## When to Use

Load this skill when:
- Starting work on unfamiliar parts of the codebase
- Need to understand music theory domain logic
- Tracing state flow from store to components
- Adding new features and need to follow existing patterns

---

## Domain: Music Theory Engine

### Core Files
| File | Purpose |
|------|---------|
| `src/lib/music-theory/engine.ts` | Main calculations: calculateHarmony(), chord building |
| `src/lib/music-theory/types.ts` | Note, Tonality, Chord, HarmonyResult types |
| `src/lib/music-theory/constants.ts` | Scale patterns, chord quality definitions |

### Key Functions in engine.ts
- `calculateHarmony(root, tonality)` → HarmonyResult (main entry point)
- `getScale(root, tonality)` → Note[]
- `buildChord(root, quality)` → Chord
- `getParallelKey(key)` → KeyConfig

### Data Flow
```
User action (spin/select)
    ↓
useAppStore.setKey(root, tonality)
    ↓
calculateHarmony(root, tonality)
    ↓
harmonyResult updated in store
    ↓
Components re-render with new chords/scale/cadences
```

---

## Component Patterns

### Dashboard Cards
Each card in `src/components/dashboard/`:
1. Receives data from useAppStore()
2. Displays specific aspect of HarmonyResult
3. Uses styled-components with theme

**Example: HarmonicFieldCard**
- Reads `harmonyResult.chords`
- Displays diatonic + parallel + melodic/harmonic chords
- Chord buttons trigger key changes (future feature)

### Roulette Flow
```
RouletteContainer
├── WheelCanvas (Framer Motion animation)
└── SpinButton
```

1. User clicks SpinButton
2. `spin()` called → `isSpinning = true`
3. WheelCanvas animates
4. Animation ends → `setKey(randomRoot, randomTonality)`
5. `isSpinning = false`

### UI Components
- `src/components/ui/` contains primitives
- Each has minimal props, styled internally
- Theme accessed via `${({ theme }) => theme.colors.xxx}`

---

## State Patterns

### useAppStore (Main application state)
```typescript
// Reading state
const { currentKey, harmonyResult } = useAppStore();

// Actions
setKey(root, tonality);  // Changes key, recalculates harmony
spin();                   // Starts roulette animation
setSpinning(bool);        // Animation state control
```

### Persistence
- Uses `zustand/middleware/persist`
- Only `currentKey` and `userTier` persisted
- `harmonyResult` recalculated on rehydration

---

## Styling Conventions

### Theme Structure (`src/styles/theme.ts`)
```typescript
theme.colors: {
  primary, secondary, background, text,
  accent, error, success, muted
}
theme.fonts: { body, heading }
theme.spacing: { xs, sm, md, lg, xl }
```

### Component Styling Pattern
```typescript
const StyledCard = styled.div`
  background: ${({ theme }) => theme.colors.background};
  padding: ${({ theme }) => theme.spacing.md};
  border-radius: 8px;
`;
```

---

## i18n Workflow

### Adding a Translation
1. Add key to all locale files in `src/locales/`
2. Use in component: `t('namespace.key')`

### Key Naming Convention
```
feature.element.state
e.g., roulette.spinButton.spinning
      dashboard.scaleCard.title
```

---

## Feature Areas Quick Reference

| Feature | Components | Store | Key Files |
|---------|------------|-------|-----------|
| Roulette | WheelCanvas, SpinButton, RouletteContainer | useAppStore | roulette/* |
| Dashboard | ScaleRefCard, HarmonicFieldCard, CadenceCard | useAppStore | dashboard/* |
| User Area | ProfileCard, SubscriptionCard, Billing/* | useUserStore | user/*, UserArea |
| Premium | PremiumToolbar, PremiumPlaceholder | useAppStore.userTier | premium/* |
| Theme | GlobalStyle, theme.ts | - | styles/* |

---

## Common Tasks Guide

### Add a new dashboard card
1. Create in `src/components/dashboard/NewCard.tsx`
2. Read from `useAppStore().harmonyResult`
3. Style with styled-components
4. Import in `Dashboard.tsx`
5. Add i18n keys to all locale files

### Modify music theory logic
1. Locate function in `engine.ts`
2. Check types in `types.ts`
3. Run dev server to test changes
4. Verify all tonalities work correctly

### Add new route
1. Create page in `src/pages/NewPage/`
2. Add Route in `App.tsx`
3. Consider adding to MainLayout if needs header

---

## Squad Integration

This project has a specialist squad in `../.github/agents/`. Use the `product-squad` skill for orchestration.

### When to Recommend Specialists

| Task | Specialist | VS Code Command |
|------|------------|-----------------|
| Define user stories | SeniorMusicProductOwner | `@SeniorMusicProductOwner` |
| Design user flows | SeniorMusicUXDesigner | `@SeniorMusicUXDesigner` |
| Architecture decisions | SeniorMusicAppDeveloper | `@SeniorMusicAppDeveloper` |
| Break down tasks | SeniorTaskPlanner | `@SeniorTaskPlanner` |
| Code review | SeniorCodeReviewer | `@SeniorCodeReviewer` |

### Related Skills

| Skill | Use When |
|-------|----------|
| `product-squad` | Orchestrating multiple specialists |
| `feature-workflow` | Implementing a new feature |
| `bugfix-workflow` | Fixing a bug |
| `refactor` | Improving code structure |
| `web-design-reviewer` | Visual/UI review |

---

## Feature Roadmap

### Built Features

| Feature | Status | Description |
|---------|--------|-------------|
| Roulette | ✅ Complete | Random key/tonality selector |
| Scale Reference Card | ✅ Complete | Display scale notes |
| Harmonic Field Card | ✅ Complete | Diatonic + borrowed chords |
| Cadence Card | ✅ Complete | Suggested cadences |
| Premium Badge | ✅ Complete | User tier indicator |
| i18n | ✅ Complete | EN/PT-BR/ES support |

### Planned Features

| Feature | Priority | Description |
|---------|----------|-------------|
| Chord Playback | High | Audio preview of chords |
| Progression Builder | High | Save/load chord progressions |
| Export Options | Medium | PDF, MIDI, MusicXML export |
| Practice Mode | Medium | Random key practice drills |
| History | Low | Recent keys/chords used |

---

## Premium Tier System

### User Tiers

| Tier | Features |
|------|----------|
| `free` | Basic roulette, scale display |
| `pro` | All features, export, progression builder |

### Implementation Pattern

```typescript
import { useAppStore } from '@/store/useAppStore';

export function GatedFeature() {
  const { userTier } = useAppStore();
  
  if (userTier !== 'pro') {
    return <PremiumPlaceholder featureName="Feature Name" />;
  }
  
  return <ActualFeature />;
}
```

### Store State

```typescript
interface AppState {
  userTier: 'free' | 'pro';
  // ...
}
```

### Persistence

- `userTier` persisted to localStorage via Zustand persist middleware

---

## Project Structure Summary

```
src/
├── components/
│   ├── dashboard/     # ScaleRef, HarmonicField, Cadence cards
│   ├── roulette/      # Wheel, SpinButton, Container
│   ├── ui/            # Button, Card, Badge primitives
│   ├── premium/       # PremiumToolbar, PremiumPlaceholder
│   ├── layout/        # MainLayout wrapper
│   └── user/          # UserArea components
├── lib/
│   └── music-theory/
│       ├── engine.ts  # Harmony calculations
│       ├── types.ts   # Note, Tonality, Chord, etc.
│       └── constants.ts # Scale patterns, intervals
├── store/
│   ├── useAppStore.ts # Main state (key, harmony, tier)
│   └── useUserStore.ts # User profile, billing
├── pages/
│   ├── Main/          # Roulette + Dashboard
│   └── UserArea/      # Settings, subscription
├── locales/
│   ├── en.json        # English translations
│   ├── pt-br.json     # Portuguese translations
│   └── es.json        # Spanish translations
└── styles/
    ├── theme.ts       # Color palette, spacing
    └── GlobalStyle.ts # Base styles
```
