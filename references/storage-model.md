# Storage Model

## Local working directory

Use:

```text
.learnings/
```

Recommended structure:

```text
.learnings/
  inbox.md
  errors.md
  preferences.md
  decisions.md
  working-state.md
  review-candidates.md
  review-history/
```

## Intended use

### inbox.md
Quick capture for items not yet classified.

### errors.md
Mistakes, root causes, fixes, prevention rules.

### preferences.md
User preferences and collaboration patterns.

### decisions.md
Stable decisions and repeatable rules.

### working-state.md
Current environment assumptions, temporary constraints, operational notes.

### review-candidates.md
Items waiting for formal review.

### review-history/
Review summaries and approval outcomes.

## Relation to memory

- `.learnings/` = working layer
- plugin memory = recall layer for durable items
- `MEMORY.md` = human-readable long-term layer
- `SOUL.md` = identity/principles/boundaries layer, human-approved only
