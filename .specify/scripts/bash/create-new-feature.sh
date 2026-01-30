#!/bin/bash

# Parse arguments
JSON_OUTPUT=false
SHORT_NAME=""
NUMBER=0
FEATURE_DESCRIPTION=""

while [[ $# -gt 0 ]]; do
    case $1 in
        -Json)
            JSON_OUTPUT=true
            shift
            ;;
        -ShortName)
            SHORT_NAME="$2"
            shift 2
            ;;
        -Number)
            NUMBER="$2"
            shift 2
            ;;
        *)
            FEATURE_DESCRIPTION="$*"
            break
            ;;
    esac
done

# Check if feature description provided
if [ -z "$FEATURE_DESCRIPTION" ]; then
    echo "Usage: $0 [-Json] [-ShortName <name>] [-Number N] <feature description>"
    exit 1
fi

# Function to convert to clean branch name
convert_to_clean_branch_name() {
    local name="$1"
    echo "$name" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]/-/g' | sed 's/--*/-/g' | sed 's/^-\|-$//g'
}

# Generate branch suffix
if [ -n "$SHORT_NAME" ]; then
    branch_suffix=$(convert_to_clean_branch_name "$SHORT_NAME")
else
    # Extract meaningful words from description
    branch_suffix=$(echo "$FEATURE_DESCRIPTION" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9 ]/ /g' | awk '
    BEGIN {
        # Define stop words
        stop_words["i"] = 1; stop_words["a"] = 1; stop_words["an"] = 1; stop_words["the"] = 1;
        stop_words["to"] = 1; stop_words["for"] = 1; stop_words["of"] = 1; stop_words["in"] = 1;
        stop_words["on"] = 1; stop_words["at"] = 1; stop_words["by"] = 1; stop_words["with"] = 1;
        stop_words["from"] = 1; stop_words["is"] = 1; stop_words["are"] = 1; stop_words["was"] = 1;
        stop_words["were"] = 1; stop_words["be"] = 1; stop_words["been"] = 1; stop_words["being"] = 1;
        stop_words["have"] = 1; stop_words["has"] = 1; stop_words["had"] = 1; stop_words["do"] = 1;
        stop_words["does"] = 1; stop_words["did"] = 1; stop_words["will"] = 1; stop_words["would"] = 1;
        stop_words["should"] = 1; stop_words["could"] = 1; stop_words["can"] = 1; stop_words["may"] = 1;
        stop_words["might"] = 1; stop_words["must"] = 1; stop_words["shall"] = 1; stop_words["this"] = 1;
        stop_words["that"] = 1; stop_words["these"] = 1; stop_words["those"] = 1; stop_words["my"] = 1;
        stop_words["your"] = 1; stop_words["our"] = 1; stop_words["their"] = 1; stop_words["want"] = 1;
        stop_words["need"] = 1; stop_words["add"] = 1; stop_words["get"] = 1; stop_words["set"] = 1;
    }
    {
        for(i = 1; i <= NF; i++) {
            word = $i
            if(length(word) >= 3 && !stop_words[word]) {
                if(count < 4) {
                    printf("%s%s", (count > 0 ? "-" : ""), word)
                    count++
                }
            }
        }
    }')
fi

# Determine branch number
if [ $NUMBER -eq 0 ]; then
    # Look for highest numbered specs directory
    highest_num=0
    if [ -d "specs" ]; then
        for dir in specs/*; do
            if [ -d "$dir" ]; then
                dir_name=$(basename "$dir")
                num=$(echo "$dir_name" | sed 's/^\([0-9]\+\).*/\1/')
                if [ "$num" -gt "$highest_num" ] 2>/dev/null; then
                    highest_num=$num
                fi
            fi
        done
    fi
    NUMBER=$((highest_num + 1))
fi

# Format the feature number with leading zeros
feature_num=$(printf "%03d" $NUMBER)
branch_name="${feature_num}-${branch_suffix}"

# Create specs directory
mkdir -p "specs/$branch_name"

# Create spec file
spec_file="specs/$branch_name/spec.md"

# Create the spec file content
cat > "$spec_file" << 'EOF'
# Feature Specification: [FEATURE_DESCRIPTION]

## Overview

[Feature overview goes here]

## User Scenarios & Testing

[User scenarios and testing requirements go here]

## Functional Requirements

[Detailed functional requirements go here]

## Non-Functional Requirements

[Performance, security, and other non-functional requirements go here]

## Success Criteria

[Measurable success criteria go here]

## Key Entities

[Data entities and models go here]

## Assumptions

[Any assumptions made during specification go here]

## Dependencies

[Any dependencies on other systems/features go here]

## Scope

[In scope and out of scope items go here]

## Constraints

[Any constraints that impact the solution go here]

## Open Questions

[Any open questions that need to be answered go here]
EOF

# Replace placeholder in the spec file using a different delimiter to handle special characters
sed -i.bak "s|\[FEATURE_DESCRIPTION\]|$FEATURE_DESCRIPTION|g" "$spec_file"
rm -f "$spec_file.bak"

# Create checklist directory
mkdir -p "specs/$branch_name/checklists"

# Output results
if [ "$JSON_OUTPUT" = true ]; then
    echo "{\"BRANCH_NAME\":\"$branch_name\",\"SPEC_FILE\":\"$spec_file\",\"FEATURE_NUM\":\"$feature_num\"}"
else
    echo "BRANCH_NAME: $branch_name"
    echo "SPEC_FILE: $spec_file"
    echo "FEATURE_NUM: $feature_num"
fi