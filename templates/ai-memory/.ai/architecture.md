# System Architecture

> **Purpose:** Document the simplest, zero-cost technical design that satisfies `.ai/prd.md` before any application code is written.
> **Owner:** `software-architect`

## 1. Key Technical Requirements

- [TODO: Core requirement from `prd.md`, e.g., local data storage, static pages, offline support]

## 2. Technology Choices & Cost Classification

*(Use `core/zero-cost-policy.md` hierarchy: `Local and Open-Source Tools`, `Genuinely Free Tiers` (without payment details), or `Paid Options (Only with Approval)`.)*

| Layer | Choice | Cost Category | Why Chosen |
| --- | --- | --- | --- |
| Frontend | [TODO: e.g., HTML/CSS/JS] | Local and Open-Source Tools | [TODO: Simple, zero build step] |
| Backend | [TODO: e.g., None / Python / Node.js] | Local and Open-Source Tools | [TODO: Runs locally] |
| Storage | [TODO: e.g., None / SQLite] | Local and Open-Source Tools | [TODO: Single local file, no server] |

## 3. Proposed Folder Structure

```text
[TODO: Add minimal project folder tree]
```

## 4. Data Flow & AI Necessity

- **Data Flow:** [TODO: User action -> Frontend -> Backend/Storage -> Response]
- **AI Necessity Check:** [TODO: Is AI genuinely needed, or is standard deterministic code simpler and free?]

## 5. Security & Privacy Basics

- [TODO: Input validation, `.gitignore` for `.env*` and local DBs, no hardcoded secrets]

## 6. Alternatives Considered & Avoided

- **[TODO: Complex option avoided]:** Avoided because [TODO: reason, e.g., adds unnecessary dependencies or cost].

## 7. Gate 2 Approval

- **Status:** `[ ] Pending` / `[ ] Approved`
- **Approved By:** [TODO: Human name & date]
