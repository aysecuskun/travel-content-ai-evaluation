# Bulk Scenario Preparation

The manual scenarios and approved factuality Gold Labels already exist. This command transfers the prepared data into the existing evaluation package contract; it does not create new test scenarios or make factuality decisions.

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

Only scenarios with captured independent evidence are included in the executable package. All other scenario IDs are retained in the preparation report with a blocker reason; missing evidence is not fabricated and blocked scenarios are not silently discarded. As evidence is added to the shared capture dataset, rerunning this one command automatically expands the package.

The current evidence capture contains shared independent references for GAL-ACC-001 and GAL-ACC-002. This is a structural preparation step, not an AI evaluation run. It makes no external API calls.
