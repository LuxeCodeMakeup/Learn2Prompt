# Learn2Prompt · Multi-agent authoring workflow

## Start a module

For a course-authoring request, the coordinator reads the current user request, the relevant [roadmap row](ROADMAP.md), the preceding module, the project files and the [source register](SOURCES.md). Work on the requested module. Use the user's review boundary before continuing to another module. Keep the public repository updated with verified learning materials when authorized. Reserve the final release for the complete course.

Use this prompt to start the next approved module in a fresh chat from the course root.

```text
Use the multi-agent workflow in AGENTS.md to build Module <NN> from ROADMAP.md.
Delegate the independent assignments in parallel. Give each worker an exclusive
file list and the same acceptance criteria. Verify the integrated result, resolve
review findings and deliver the illustrated PDF, lesson, exercises and review ZIP.
Stop at this module's review point.
```

## Divide work by output

The coordinator owns the handoff. Only the coordinator dispatches workers. Start independent work together. Defer checks of a new example until its author supplies runnable files. If agents are unavailable, execute these assignments in dependency order.

![Module 04 example with two code assignments, practice, illustrations and independent review](handbooks/assets/04-lanes.svg)

| Owner | Exclusive writes | Input and return |
|---|---|---|
| Coordinator | Lesson, summary, shared indexes, source register, workflow, build scripts, verification record, PDFs and ZIP | Fix scope, verify source passages, write the two worked examples and integrate all changes. |
| Example author | Named lab subdirectory within the module, or a disposable copy for a focused edit | Receive the brief, interface, fixtures and allowed paths. Return tree, diff, commands, failures and passing runs. |
| Practice author | `exercises/NN-{G,I,Q}.md` and `solutions/NN-{G,I,Q}.md` | Receive case IDs, runnable entry points and expected results. Return guided and independent tasks, quiz and matched solutions. |
| Illustrator | `handbooks/assets/NN-*.md` and assigned `NN-*` figures | Receive the example states and sources. Return reading, transfer and evidence notes with checked labels, units and attribution. |
| Independent reviewer | Read-only inspection and temporary test copies | After integration, run the lesson as a student. Return blocking findings with paths, observed outputs and a suggested correction. |

For two independent examples, use separate authors with separate paths. Reserve all edits to shared files for the coordinator. If two assignments need the same file, return the requested change to the coordinator. If a worker fails, reassign only its unfinished work after it stops.

### Handoff decisions

| Checkpoint | Continue when | If the check fails |
|---|---|---|
| Before parallel work | Every worker has the same inputs, expected rows or outputs, source IDs and assigned paths. | Resolve the missing detail once and send the same answer to all affected workers. |
| Before combining work | Each producer has returned actual commands, results and remaining uncertainties. | Reproduce the disagreement against the same starting files. Update the affected examples and solutions together. |
| Before delivery | A separate reviewer has replayed the steps. The coordinator has resolved findings and verified the revised files, PDF and archive. | Return the smallest failing case to the file owner. Repeat the affected checks after the repair. |
| Before the next module | The user has reviewed the current module and asked to continue. | Keep the current module available for feedback. |

## Dispatch template

```text
Module and outcome: [number, title, study time, skill to demonstrate]
Assignment and exact writable paths: [one owner per file]
Read-only inputs: [project revision or snapshot, reference IDs, interfaces]
Case contract: [initial state, action, expected output, error case]
Dependencies: [what is available, what must wait]
Return: changed paths, commands with working directories, actual outcomes,
assumptions and remaining gaps. Use temporary data. Do not delegate or publish.
```

Write STE-inspired explanations and reasoning in Eastern Armenian. Use English headings, prompts, commands, tasks, answers, technical terms and repository administration. Define new terms on first use. Use a prediction before a reveal. Label reconstructed AI outputs and synthetic data. Preserve original reference projects during failure demonstrations.

## Integrate and verify

1. Reconcile the workers’ actual files with the case contract. Reproduce each command in a fresh temporary copy. Verify that a failure exercise fails for its stated reason, then passes after the fix.
2. Check independent changes against the same baseline. Inspect a diff for unintended edits. Resolve mismatches before building dependent material.
3. Register the module and its source IDs in [the PDF builder](tools/build_handbooks.py). Update navigation and the learner checklist. Preserve learner checkmarks. Check each new file for private data and add only approved course paths to the [review file list](tools/review-files.txt).
4. Use the [handbook setup](handbooks/README.md). Run the review command below with the chosen module number. Inspect the rendered pages. Ask the independent reviewer to check the integrated module.
5. Fix reproducible findings. Rebuild affected outputs and record the results and omissions in [the verification record](VERIFICATION.md). Run the archive command after integration. Send the PDF, lesson and ZIP for review.

```sh
.venv-pdf/bin/python -B tools/prepare_review.py 04
.venv-pdf/bin/python -B tools/prepare_review.py 04 --archive ../Learn2Prompt-Module-04.zip
```

The review command checks structure, assignment alignment, unresolved outlines and the built handbook. The archive step checks links again in an extracted copy. Use a new output path for each review. Behavioral evidence and editorial review remain part of the coordinator's handoff.

## GitHub updates

1. Confirm the intended owner and repository before publishing. Keep the current completion status visible in the README.
2. Review the staged paths against `tools/review-files.txt`. Include the PDFs, illustrations, runnable examples and test data. Exclude personal progress, credentials, database files and environments.
3. Push the verified commit without rewriting remote history. Check the public visibility, clone the repository into a fresh directory and compare its commit with the local one. Run the structure check and the relevant tests from that clone.
