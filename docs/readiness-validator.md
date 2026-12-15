# Readiness Validator — First Implemented Component

## Purpose

The Readiness Validator checks whether an evaluation package may enter execution. It does not judge factual correctness and does not generate evaluator predictions.

## Checks

- Required evaluation metadata, dataset revision, and policy version.
- Unique test IDs and supported execution modes.
- Fixed SUT artifact reference and hash.
- Evidence entries and content hashes.
- Required human Gold Label approval.
- Gold Label and human-rationale leakage into evaluator input.
- Evaluator/prompt versions, timeout, and retry configuration.
- Existing active run for the same evaluation revision.

Any blocking finding returns `ready=false`. The validator never repairs data or assumes approval.

## Run tests

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Current limitations

- Accepts a Python mapping; file/CLI/API loading is not implemented yet.
- Checks that hash values are present but does not calculate or verify hashes against artifact bytes.
- Does not semantically assess whether evidence supports a claim.
- Checks approval status metadata; it does not authenticate the reviewer or verify the underlying human decision.
- Persistent workflow storage, authentication, and audit event storage are not implemented yet.
