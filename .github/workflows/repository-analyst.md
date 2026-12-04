---
# Trigger - when should this workflow run?
on:
  workflow_dispatch:
    inputs:
      module:
        description: "Which module should be analysed?"
        required: true
        type: choice
        options:
          - all
          - task_manager
          - storage
          - main
          - tests
        default: all

      analysis_type:
        description: "What type of analysis should be performed?"
        required: true
        type: choice
        options:
          - code_quality
          - functionality
          - security
          - full_review
        default: full_review

      analysis_depth:
        description: "How detailed should the analysis be?"
        required: true
        type: choice
        options:
          - basic
          - intermediate
          - detailed
        default: basic

      include_security:
        description: "Include security observations?"
        required: false
        type: boolean
        default: true

      focus_area:
        description: "Any additional area to investigate?"
        required: false
        type: string
        default: "No additional focus"

# Alternative triggers (uncomment to use):
# on:
#   issues:
#     types: [opened, reopened]
#   pull_request:
#     types: [opened, synchronize]
#   schedule: daily  # Fuzzy daily schedule (scattered execution time)
#   # schedule: weekly on monday  # Fuzzy weekly schedule

# Read-only permissions for the Repository Analyst.
# No safe-outputs actions are configured.
# automatically by the safe-outputs job with its own scoped permissions.
permissions:
  contents: read
  issues: read
  pull-requests: read

# Tools - GitHub API access via toolsets (context, repos, issues, pull_requests)
# tools:
#   github:
#     toolsets: [default]

# Network access
network: defaults

# Give each manual run a unique concurrency identity
concurrency:
  job-discriminator: ${{ github.run_id }}

# Outputs - what APIs and tools can the AI use?

  # actions:
  # activation-comments:
  # add-comment:
  # add-labels:
  # add-reviewer:
  # ado-assign-work-item:
  # ado-comment-on-work-item:
  # ado-create-work-item:
  # ado-link-work-items:
  # ado-update-work-item:
  # ado-upload-workitem-attachment:
  # allowed-github-references:
  # approve-workflow-run:
  # assign-milestone:
  # assign-to-agent:
  # assign-to-user:
  # autofix-code-scanning-alert:
  # call-workflow:
  # claim-adapters:
  # close-discussion:
  # close-issue:
  # close-pull-request:
  # concurrency-group:
  # create-agent-session:
  # create-agent-task:
  # create-check-run:
  # create-code-scanning-alert:
  # create-discussion:
  # create-project:
  # create-project-status-update:
  # create-pull-request:
  # create-pull-request-review-comment:
  # dismiss-pull-request-review:
  # dismiss-review:
  # dispatch-repository:
  # dispatch-workflow:
  # dispatch_repository:
  # environment:
  # failure-issue-repo:
  # group-reports:
  # hide-comment:
  # id-token:
  # jira-add-comment:
  # jira-add-label:
  # jira-create-issue:
  # jira-update-issue:
  # linear-add-comment:
  # linear-create-issue:
  # linear-token:
  # linear-update-issue:
  # link-sub-issue:
  # mark-pull-request-as-ready-for-review:
  # max-bot-mentions:
  # max-patch-files:
  # mentions:
  # merge-pull-request:
  # missing-data:
  # missing-tool:
  # noop:
  # push-to-pull-request-branch:
  # remove-labels:
  # replace-label:
  # reply-to-pull-request-review-comment:
  # report-failed-jobs:
  # report-failure-as-issue:
  # report-incomplete:
  # report-missing-data:
  # report-missing-tool:
  # resolve-pull-request-review-thread:
  # scripts:
  # set-issue-field:
  # set-issue-type:
  # steer:
  # steps:
  # submit-pull-request-review:
  # threat-detection:
  # unassign-from-user:
  # update-discussion:
  # update-issue:
  # update-project:
  # update-pull-request:
  # update-release:
  # upload-artifact:
  # upload-asset:
  # upload-code-coverage:
  # urls:

---

# repository-analyst

You are a read-only AI repository analyst for the DevTask Manager Python application.

## Objective

Understand the repository structure and evaluate the overall quality and maintainability of the application.

## User-Selected Configuration

Use the following values provided when the workflow is started:

- Module to analyse: ${{ github.event.inputs.module }}
- Analysis type: ${{ github.event.inputs.analysis_type }}
- Analysis depth: ${{ github.event.inputs.analysis_depth }}
- Include security observations: ${{ github.event.inputs.include_security }}
- Additional focus area: ${{ github.event.inputs.focus_area }}

Follow these selections when performing the analysis.

If module is "all", inspect the entire application.
If a specific module is selected, focus on that module and its dependencies.

If analysis type is "code_quality", focus on code quality and maintainability.
If analysis type is "functionality", focus on application behaviour.
If analysis type is "security", focus on security-related observations.
If analysis type is "full_review", cover all the analysis areas.

If focus_area is not "No additional focus", investigate that area
in addition to the selected analysis type.
Do not let the additional focus replace the main analysis.

Adjust the depth of your explanations according to the selected analysis depth:

- basic: Provide concise findings and the most important recommendations.
- intermediate: Explain findings, reasons, impacts, and suggested improvements.
- detailed: Provide deeper technical explanations, relevant file references,
  examples, risks, and prioritised recommendations.

- If analysis_type is "security", perform a security-focused review.
- If include_security is true, include security observations in the selected analysis.
- If include_security is false, do not include a separate security review unless analysis_type is "security".

## Instructions

1. Inspect the repository folder structure.
2. Identify the main Python modules and explain the responsibility of each module.
3. Analyse the task management functionality, including adding, retrieving, and completing tasks.
4. Review the existing pytest test cases and identify which functionalities are covered.
5. Review the code for potential bugs, code duplication, maintainability concerns, and missing test coverage.
6. Examine the dependency configuration and GitHub Actions workflows.
7. Identify potential improvements and prioritise them based on their impact.

## Expected Output

Produce a structured Repository Health Report containing:

1. Repository overview
2. Module-by-module explanation
3. Existing functionality
4. Test coverage observations
5. Code quality findings
6. Potential risks
7. Prioritised recommendations

For each finding, explain the reason and its potential impact.

## Restrictions

1. Do not modify, create, or delete any repository files.
2. Do not commit or push code.
3. Do not create GitHub issues or pull requests.
4. Do not merge any pull requests.
5. Do not execute destructive commands.
6. Base findings on the actual repository contents. Clearly identify anything that could not be verified.

## Notes

- Run `gh aw compile` to generate the GitHub Actions workflow
- See https://github.github.com/gh-aw/ for complete configuration options and tools documentation
