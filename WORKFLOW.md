# Opt-in workflow instruction / 默认开工规则

Copy this text into your own project-level agent instructions (do not replace unrelated rules):

> For substantial new projects, deliverables or material scope changes, invoke the installed `project-preflight` skill before drafting or building. Use available authorized tools to research comparable artifacts and positive/negative feedback, convert relevant evidence into acceptance criteria, challenge the brief and revise it. Send the revised brief and criterion IDs into the existing workflow. Verify the delivered result against those IDs. Clearly mark unavailable sources and assumptions. For small edits, factual answers and urgent fixes, use a proportional check instead. Do not override user intent, approval boundaries or existing project-specific requirements.

Installing a skill alone does not automatically modify project instructions. In an agent workflow, explicitly schedule a preflight stage before the existing planning/creation stage. Pass the report as an artifact. A HOLD blocks only the affected work; conditional reversible tasks may proceed with explicit assumptions. Save the agreed planning baseline before work. At delivery, attach a separate result report, compare against the unchanged baseline, and record any explicit revisions before comparing to a revised baseline.
