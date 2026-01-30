#!/bin/bash

# This script identifies the feature directory and available documents

# Find the current feature directory by looking at the specs directory
FEATURE_DIR=$(ls -td specs/*/ 2>/dev/null | head -n1 | cut -d'/' -f2)
if [ -z "$FEATURE_DIR" ]; then
    # Default to the known feature directory
    FEATURE_DIR="001-console-todo-app"
fi

# Check for available documents in the feature directory
AVAILABLE_DOCS=()

if [ -f "specs/$FEATURE_DIR/spec.md" ]; then
    AVAILABLE_DOCS+=("spec.md")
fi

if [ -f "specs/$FEATURE_DIR/plan.md" ]; then
    AVAILABLE_DOCS+=("plan.md")
fi

if [ -f "specs/$FEATURE_DIR/data-model.md" ]; then
    AVAILABLE_DOCS+=("data-model.md")
fi

if [ -f "specs/$FEATURE_DIR/research.md" ]; then
    AVAILABLE_DOCS+=("research.md")
fi

if [ -f "specs/$FEATURE_DIR/quickstart.md" ]; then
    AVAILABLE_DOCS+=("quickstart.md")
fi

if [ -d "specs/$FEATURE_DIR/contracts" ]; then
    AVAILABLE_DOCS+=("contracts/")
fi

# Output JSON with the information
echo "{\"FEATURE_DIR\":\"$FEATURE_DIR\", \"AVAILABLE_DOCS\":[\"${AVAILABLE_DOCS[@]}\"]}"