# Readiness Validator — First Implemented Component

## Purpose

The Readiness Validator checks whether an evaluation package may enter execution. It does not judge factual correctness and does not generate evaluator predictions.

## Checks

- Required evaluation metadata, dataset revision, and policy version.
- Unique test IDs, supported execution modes, and execution-plan consistency.
- Fixed SUT artifact reference, supplied UTF-8 content, and verified SHA-256 hash.
- Evidence entries with unique IDs within each scenario, supplied UTF-8 content, and verified SHA-256 hashes.
- Evaluator evidence references must resolve to evidence IDs in the same scenario.
- Required human Gold Label approval and corresponding human-review plan flag.
- Gold Label and human-rationale leakage into evaluator input.
- Evaluator/prompt versions, timeout, and retry configuration.
- Existing active run for the same evaluation revision.

Any blocking finding returns `ready=false`. The validator never repairs data or assumes approval.

## Hash contract

The MVP validates hashes over the exact UTF-8 strings provided in `artifact_content` and each evidence item's `content`. The declared format is `sha256:<64 lowercase hexadecimal characters>`. This is an integrity check over supplied content, not a filesystem fetch or proof of who authored the content. A future artifact/evidence store adapter can load immutable bytes and pass them through the same verification boundary.

## Run tests

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Current limitations

- Accepts a Python mapping; file/CLI/API loading is not implemented yet.
- Hash verification currently covers content strings embedded in the package; it does not retrieve bytes from external artifact references or a persistent evidence store.
- Does not semantically assess whether evidence supports a claim.
- Checks approval status metadata; it does not authenticate the reviewer or verify the underlying human decision.
- Execution-plan validation checks that each requested scenario mode is enabled and that required human review is enabled; it does not yet implement scheduling or execution.
- Persistent workflow storage, authentication, and audit event storage are not implemented yet.
