# Bulk Scenario Preparation

The 29 manual scenarios and their factuality Gold Labels already exist. This command transfers the prepared data into the existing evaluation package contract; it does not create new test scenarios or make factuality decisions.

Run from the repository root:

```cmd
python -m ai_eval_automation.bulk_package ^
  --manifest datasets/galata-tower/evaluation-scenarios/factuality-scenario-manifest-v1.json ^
  --gold-labels datasets/galata-tower/gold-labels/gold-labels-v2.json ^
  --evidence datasets/galata-tower/evidence-captures/factuality-evidence-capture-v1.json ^
  --artifact-record datasets/galata-tower/content-draft-7-input-record.md ^
  --package-output datasets/galata-tower/automated/GALATA-ISSUE-1-bulk-package.json ^
  --report-output datasets/galata-tower/reports/GALATA-ISSUE-1-preparation-report.json
```

The builder checks that manifest IDs and approved Gold Label IDs match, extracts the original ContentDraft section text, validates evidence content hashes and provenance metadata, and creates factuality-only evaluator inputs. Gold Label values and human rationales are never copied into the package or evaluator input.

The evidence capture dataset v2 maps independent reference records to all 29 scenario IDs. It preserves the original GAL-ACC-001/002 captures and adds official museum, Ministry, municipal fire department, encyclopedia, and peer-reviewed research references. Evidence content is a concise source summary with a source locator and SHA-256 integrity hash; it is not presented as a verbatim source transcript.

Conflicting historical accounts (notably 1792 vs. 1794) remain separate source records. Time-sensitive visitor information is explicitly dated: the historical brochure is not treated as current, and the current museum schedule is captured separately. Where the available evidence does not establish a claim (for example, the alleged underground tunnel or the exact historical exhibition inventory), the evidence record states that limitation rather than asserting that the claim is false.

The builder includes only scenarios with approved human review and structurally valid captured independent evidence. Any remaining blocker is retained in the preparation report; missing evidence is not fabricated and blocked scenarios are not silently discarded. Rerunning this one command automatically reflects the current evidence coverage.

This is a data-preparation and readiness-validation step, not an AI evaluation run. It makes no external API calls and does not invoke the OpenAI evaluator.
