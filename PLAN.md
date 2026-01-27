# Training Workbooks Content Plan

This document serves as a planning scaffold for developing training workbook content in the `workbooks/` folder.

---

## Style and Layout Reference

All workbooks should follow the conventions established in the example files. Refer to:

- [EXAMPLE_1.md](EXAMPLE_1.md) - NetBox Model basics (tenants, regions, sites, devices, racks, IPAM)
- [EXAMPLE_2.md](EXAMPLE_2.md) - Extending the model (Config Contexts, Custom Fields, Custom Objects)
- [EXAMPLE_3.md](EXAMPLE_3.md) - Config generation (Jinja2 templates, rendering)

### Required Sections (in order)

| Section | Purpose |
|---------|---------|
| `# Workbook N: Title` | Main heading with workbook number and descriptive title |
| `## Learning Objectives` | Bulleted list starting with "By the end of this workbook, you will be able to:" |
| `## Overview` | Brief paragraph explaining what exercises will cover |
| `## Before You Begin` | Prerequisites, credentials, setup instructions |
| `## Exercise N: Title` | One or more exercises containing tasks |

### Task Structure

Each exercise should contain multiple tasks:

```markdown
### Task N – Descriptive Title

1. Step-by-step instruction.
2. Another step with context.
3. Final step to complete the task.
```

### Formatting Conventions

#### Tables for Settings

Use tables when configuring UI forms:

```markdown
| Setting | Description |
|---------|-------------|
| Name    | Enter **value here** |
| Status  | Select **Active** |
```

#### Callout Boxes

Use GitHub-flavored callouts for important information:

```markdown
> [!NOTE]
> Additional context or explanation.

> [!TIP]
> Helpful suggestions for the learner.

> [!WARNING]
> Critical information to avoid errors.
```

#### Code Blocks

Use fenced code blocks with language identifiers:

- `json` for JSON data
- `yaml` for YAML content
- `jinja2` or no language for templates
- `bash` for CLI commands

#### Collapsible Answers

For questions or self-check sections:

```markdown
**Question**: What happened and why?

<details>
<summary><b>Answer</b></summary>
<br>
Explanation of the answer here.

</details>
```

#### Emphasis

- Use **bold** for UI elements, button names, and values to enter
- Use `backticks` for code, file paths, and technical terms
- Use *italics* sparingly for emphasis

---

## Workbooks to Develop

### Workbook 001: Branching and Change Management

**File:** [workbooks/001_branching_changemgmt.md](workbooks/001_branching_changemgmt.md)

**Exercises & Tasks:** [WB_1_wanted.md](WB_1_wanted.md)

**Target Learning Objectives:**
- [ ] _Add objective 1_
- [ ] _Add objective 2_
- [ ] _Add objective 3_

**Planned Exercises:**

| Exercise | Title | Tasks | Status |
|----------|-------|-------|--------|
| 1 | _TBD_ | _TBD_ | Not Started |
| 2 | _TBD_ | _TBD_ | Not Started |
| 3 | _TBD_ | _TBD_ | Not Started |

**Key Concepts to Cover:**
- [ ] _Concept 1_
- [ ] _Concept 2_

**Prerequisites:**
- _What must learners complete before this workbook?_

**Notes:**
_Add planning notes, ideas, or open questions here._

---

### Workbook 002: Discovery

**File:** [workbooks/002_discovery.md](workbooks/002_discovery.md)

**Exercises & Tasks:** [WB_2_wanted.md](WB_2_wanted.md)

**Target Learning Objectives:**
- [ ] _Add objective 1_
- [ ] _Add objective 2_
- [ ] _Add objective 3_

**Planned Exercises:**

| Exercise | Title | Tasks | Status |
|----------|-------|-------|--------|
| 1 | _TBD_ | _TBD_ | Not Started |
| 2 | _TBD_ | _TBD_ | Not Started |
| 3 | _TBD_ | _TBD_ | Not Started |

**Key Concepts to Cover:**
- [ ] _Concept 1_
- [ ] _Concept 2_

**Prerequisites:**
- _What must learners complete before this workbook?_

**Notes:**
_Add planning notes, ideas, or open questions here._

---

### Workbook 003: Assurance

**File:** [workbooks/003_assurance.md](workbooks/003_assurance.md)

**Exercises & Tasks:** [WB_3_wanted.md](WB_3_wanted.md)

**Target Learning Objectives:**
- [ ] _Add objective 1_
- [ ] _Add objective 2_
- [ ] _Add objective 3_

**Planned Exercises:**

| Exercise | Title | Tasks | Status |
|----------|-------|-------|--------|
| 1 | _TBD_ | _TBD_ | Not Started |
| 2 | _TBD_ | _TBD_ | Not Started |
| 3 | _TBD_ | _TBD_ | Not Started |

**Key Concepts to Cover:**
- [ ] _Concept 1_
- [ ] _Concept 2_

**Prerequisites:**
- _What must learners complete before this workbook?_

**Notes:**
_Add planning notes, ideas, or open questions here._

---

## Workbook Template

Use this template when creating new workbook content:

```markdown
# Workbook N: Title

## Learning Objectives

By the end of this workbook, you will be able to:
- First learning objective.
- Second learning objective.
- Third learning objective.

## Overview

Brief description of what this workbook covers and why it matters.

## Before You Begin

The following prerequisites are required before beginning these exercises:

1. First prerequisite.
2. Second prerequisite.

> [!NOTE]
> Any important notes about credentials, access, or setup.

## Exercise 1: Exercise Title

In this exercise, you will accomplish the main goal of this section.

### Task 1 – Task Title

1. First step of the task.
2. Second step with details:

   | Setting | Description |
   |---------|-------------|
   | Field 1 | Enter **value** |
   | Field 2 | Select **option** |

3. Final step to complete the task.

### Task 2 – Another Task

1. Instructions continue here.
2. More steps as needed.

> [!TIP]
> Helpful tip for the learner.

## Exercise 2: Next Exercise Title

Continue with additional exercises as needed.

### Task 1 – Task Title

1. Steps for this task.

**Question**: What did you observe?

<details>
<summary><b>Answer</b></summary>
<br>
Explanation of the expected outcome.

</details>
```

---

## Progress Tracker

| Workbook | Planning | Draft | Review | Complete |
|----------|----------|-------|--------|----------|
| 001 Branching & Change Mgmt | [ ] | [ ] | [ ] | [ ] |
| 002 Discovery | [ ] | [ ] | [ ] | [ ] |
| 003 Assurance | [ ] | [ ] | [ ] | [ ] |

---

## Open Questions

_Track any decisions that need to be made:_

1. _Question 1_
2. _Question 2_
