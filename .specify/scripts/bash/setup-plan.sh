#!/bin/bash

# This is a simplified version of the PowerShell setup-plan.ps1 script

# Find the current branch number by looking at the directory structure
BRANCH=$(basename $(pwd))
if [[ "$BRANCH" =~ ^[0-9]{3}- ]]; then
    # Current directory looks like a feature branch
    FEATURE_BRANCH="$BRANCH"
else
    # Look for the most recently created feature directory in specs/
    FEATURE_BRANCH=$(ls -td specs/*/ 2>/dev/null | head -n1 | cut -d'/' -f2)
    if [ -z "$FEATURE_BRANCH" ]; then
        # Default to first available branch if none found
        FEATURE_BRANCH="001-console-todo-app"
    fi
fi

SPEC_FILE="specs/$FEATURE_BRANCH/spec.md"
IMPL_PLAN="specs/$FEATURE_BRANCH/plan.md"

# Create the implementation plan file with template content
cat > "$IMPL_PLAN" << 'EOF'
# Implementation Plan: [FEATURE NAME]

**Feature**: `[FEATURE_BRANCH]`
**Created**: [DATE]
**Status**: Draft
**Author**: [AUTHOR]

## Technical Context

**System Architecture**:
- [NEEDS CLARIFICATION: what is the overall system architecture?]

**Technology Stack**:
- [NEEDS CLARIFICATION: what technologies will be used?]

**Dependencies**:
- [NEEDS CLARIFICATION: what external dependencies are required?]

**Integration Points**:
- [NEEDS CLARIFICATION: how does this integrate with existing systems?]

**Security Considerations**:
- [NEEDS CLARIFICATION: what security aspects need attention?]

**Performance Requirements**:
- [NEEDS CLARIFICATION: what are the performance expectations?]

## Constitution Check

**Principle Alignment**: [Validate against .specify/memory/constitution.md]

**Gates**:
- ❌ [Gate check: identify any constitutional violations]
- ❌ [Gate check: verify all principles are followed]

## Phase 0: Outline & Research

### Research Tasks

- [ ] [Research task 1]
- [ ] [Research task 2]
- [ ] [Research task 3]

### Expected Deliverables

- [ ] research.md - Consolidated findings
- [ ] data-model.md - Entity definitions
- [ ] contracts/ - API specifications
- [ ] quickstart.md - Setup guide

## Phase 1: Design & Contracts

### Data Model

- [ ] [Entity 1]: [Definition]
- [ ] [Entity 2]: [Definition]

### API Contracts

- [ ] [Endpoint 1]: [Definition]
- [ ] [Endpoint 2]: [Definition]

### Architecture

- [ ] [Component 1]: [Responsibilities]
- [ ] [Component 2]: [Responsibilities]

## Phase 2: Implementation Strategy

### Approach

- [ ] [Implementation step 1]
- [ ] [Implementation step 2]
- [ ] [Implementation step 3]

### Milestones

- [ ] [Milestone 1]: [Description]
- [ ] [Milestone 2]: [Description]
- [ ] [Milestone 3]: [Description]

## Phase 3: Testing & Validation

### Test Strategy

- [ ] Unit tests for core logic
- [ ] Integration tests for workflows
- [ ] User acceptance tests

### Validation Criteria

- [ ] All functional requirements met
- [ ] Performance benchmarks satisfied
- [ ] Security standards met

## Risks & Mitigation

- [Risk 1]: [Mitigation strategy]
- [Risk 2]: [Mitigation strategy]
- [Risk 3]: [Mitigation strategy]

## Success Metrics

- [ ] [Metric 1]: [Target]
- [ ] [Metric 2]: [Target]
- [ ] [Metric 3]: [Target]
EOF

# Output JSON with the required information
echo "{\"FEATURE_SPEC\":\"$SPEC_FILE\", \"IMPL_PLAN\":\"$IMPL_PLAN\", \"SPECS_DIR\":\"specs/$FEATURE_BRANCH\", \"BRANCH\":\"$FEATURE_BRANCH\"}"