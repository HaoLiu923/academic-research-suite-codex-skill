# ARS Mode Map For Codex

Use this file to choose the minimum ARS source files needed for a task.

## Deep Research

Read `references/source/deep-research/SKILL.md` first.

- `full`: direct research report or broad investigation.
- `quick`: short literature or topic brief.
- `socratic`: guide the user from vague idea to research question and method.
- `review`: assess research quality of provided material.
- `lit-review`: literature review, synthesis matrix, gap map.
- `fact-check`: verify claims.
- `systematic-review`: PRISMA/systematic review style workflow.

Likely supporting files:

- `deep-research/agents/research_question_agent.md`
- `deep-research/agents/bibliography_agent.md`
- `deep-research/agents/source_verification_agent.md`
- `deep-research/agents/synthesis_agent.md`
- `deep-research/references/systematic_review_protocol.md`
- `deep-research/references/mode_selection_guide.md`
- `deep-research/templates/literature_matrix_template.md`

## Academic Paper

Read `references/source/academic-paper/SKILL.md` first.

- `full`: draft a manuscript from supplied research materials.
- `plan`: Socratic chapter-by-chapter planning.
- `outline-only`: produce manuscript outline.
- `revision`: revise a draft using comments or review findings.
- `revision-coach`: turn review comments into a revision plan.
- `abstract-only`: write or revise an abstract.
- `lit-review`: write a literature-review article.
- `format-convert`: convert format/citation style.
- `citation-check`: audit citation formatting and support.
- `disclosure`: draft AI-use disclosure.

Likely supporting files:

- `academic-paper/agents/intake_agent.md`
- `academic-paper/agents/structure_architect_agent.md`
- `academic-paper/agents/draft_writer_agent.md`
- `academic-paper/agents/citation_compliance_agent.md`
- `academic-paper/agents/revision_coach_agent.md`
- `academic-paper/agents/formatter_agent.md`
- `academic-paper/templates/`

## Academic Paper Reviewer

Read `references/source/academic-paper-reviewer/SKILL.md` first.

- `full`: multi-perspective peer review.
- `quick`: concise assessment.
- `guided`: Socratic review that teaches the author.
- `methodology-focus`: method/statistics design review.
- `re-review`: verify revision responses.
- `calibration`: compare reviewer outputs against a gold set.

Likely supporting files:

- `academic-paper-reviewer/agents/eic_agent.md`
- `academic-paper-reviewer/agents/methodology_reviewer_agent.md`
- `academic-paper-reviewer/agents/domain_reviewer_agent.md`
- `academic-paper-reviewer/agents/perspective_reviewer_agent.md`
- `academic-paper-reviewer/agents/devils_advocate_reviewer_agent.md`
- `academic-paper-reviewer/agents/editorial_synthesizer_agent.md`
- `academic-paper-reviewer/templates/peer_review_report_template.md`
- `academic-paper-reviewer/templates/revision_response_template.md`

## Academic Pipeline

Read `references/source/academic-pipeline/SKILL.md` first.

Use when the user asks for end-to-end support, gives mixed materials from multiple phases, or needs state tracking across research, writing, integrity check, review, revision, and finalization.

Likely supporting files:

- `academic-pipeline/agents/pipeline_orchestrator_agent.md`
- `academic-pipeline/agents/state_tracker_agent.md`
- `academic-pipeline/agents/integrity_verification_agent.md`
- `academic-pipeline/agents/claim_ref_alignment_audit_agent.md`
- `academic-pipeline/references/pipeline_state_machine.md`
- `academic-pipeline/references/claim_verification_protocol.md`
- `shared/handoff_schemas.md`

## Slash Command Aliases

The Claude plugin commands under `references/source/commands/` are useful as intent templates. In Codex, treat them as natural-language aliases, not executable slash commands.

- `/ars-plan`: plan a paper.
- `/ars-lit-review`: run literature review workflow.
- `/ars-reviewer`: peer-review a manuscript.
- `/ars-full`: run the full pipeline.
- `/ars-outline`: outline a paper.
- `/ars-abstract`: draft/revise abstract.
- `/ars-revision`: revise manuscript.
- `/ars-revision-coach`: plan revision strategy.
- `/ars-citation-check`: audit citations.
- `/ars-format-convert`: convert style/format.
- `/ars-disclosure`: draft AI-use disclosure.
