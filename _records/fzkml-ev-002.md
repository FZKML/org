---
record_id: FZKML-EV-002
order: 2
title: A synthetic round receipt verifies against operator-supplied anchors, and a changed receipt is rejected.
description: One run of auditor-guide steps 1 to 3. The verifier accepts the demo receipt and rejects the same receipt with one released value changed.
summary: One run of the auditor guide&rsquo;s first three steps on a single host. The verifier accepted the synthetic receipt, rejected a copy with one released value changed, and reported a usage error when the trust-anchor file was missing.
status: reproduced
synthetic: true
repo: protocol
checked_on: 2026-12-10
environment: 2026-12-10, clean checkout, Linux x86_64, rustc 1.85.1, one host and one user. Re-run while preparing this site; not an independent audit.
claim: The verifier accepts the demo receipt and rejects the same receipt with one released value changed.
checked: Auditor-guide steps 1 to 3, run on one host from a clean checkout.
assumptions: Trust anchors come from the operator. One host, one user. No independence between roles is claimed.
not_established:
  - "History from one trusted authority: a verifier cannot detect an authority that forks or rolls back its own history."
  - "Operator-run setup, not a ceremony: whoever ran the Groth16 setup could forge proofs."
  - "Input truthfulness is outside the relation: a client can prove an allowed transition on adversarial but in-range inputs."
  - "One shared Rust core: a bug common to prover and verifier is not detected by verification."
limits_note: These four points are taken from the auditor guide. An accepted receipt shows consistency with the supplied anchors. Establishing the authority of those anchors is a separate question.
sources:
  - { repo: protocol, path: docs/AUDITOR-GUIDE-PILOT-A1.md, note: "the steps, expected outputs and limits" }
  - { repo: protocol, path: crates/fzkml-core/src/bin/fzkml-verify.rs, note: "the verifier and its exit codes" }
slip:
  label: ROUND RECEIPT CHECK
  status: REPRODUCED &middot; SYNTHETIC
  recorded: Recorded from a local run of the Auditor guide, steps 1 to 3, at fzkml@b61d7c3 on 2026-12-10. Synthetic fixture inputs.
  command: fzkml-verify receipt receipt.json --trust anchors.json
  rows:
    - { k: accepted, v: "true", strong: true, ref: 1 }
    - { k: model, v: "9", strong: true }
    - { k: weighted_sum, v: "36", strong: true }
    - { k: denominator, v: "4", strong: true }
    - { k: profile, v: pilot-a1, strong: true }
    - { k: release_id, v: "1ac0d430&hellip;16567bc5" }
    - { k: run_id, v: "4ac61670&hellip;f58bc371" }
    - { k: trust anchors, v: supplied by the operator, ref: 2 }
    - { k: changed receipt, v: "exit 3 &middot; release-certificate-mismatch" }
  result: 0 &middot; accepted
  notes:
    - "Accepted means: consistent with the supplied anchors. Nothing more."
    - Whether those anchors carry authority is established separately.
    - "Outside the proof: input truthfulness, setup, a single authority&rsquo;s history."
product:
  path: verify/
  label: "Verify: a guided reading of this receipt"
---

## Re-run the check yourself
{: #reproduce}

These are steps 1 to 3 of the auditor guide, with `AUDIT_DIR` set to an empty directory.

```
git clone https://github.com/FZKML/fzkml && cd fzkml
git checkout {{ site.data.sources.protocol.rev }}
export AUDIT_DIR="$(mktemp -d)"

# 1. in-process reference round
cargo build --release --locked -p fzkml-core --bin fzkml-aggregate-demo
target/release/fzkml-aggregate-demo "$AUDIT_DIR/reference-ledger.db" > "$AUDIT_DIR/reference.json"

# 2. produce a synthetic receipt and verify it
./scripts/demo-multiprocess "$AUDIT_DIR/demo" > "$AUDIT_DIR/demo.log"
cp "$AUDIT_DIR/demo/receipt.json" "$AUDIT_DIR/demo/anchors.json" "$AUDIT_DIR/"
cargo build --release --locked -p fzkml-core --bin fzkml-verify
target/release/fzkml-verify receipt "$AUDIT_DIR/receipt.json" --trust "$AUDIT_DIR/anchors.json"

# 3. change one released value; expect a rejection, then a usage error
python3 -c 'import json, sys; r = json.load(open(sys.argv[1])); r["released"]["model"] += 1; json.dump(r, open(sys.argv[2], "w"))' "$AUDIT_DIR/receipt.json" "$AUDIT_DIR/receipt-mutated.json"
target/release/fzkml-verify receipt "$AUDIT_DIR/receipt-mutated.json" --trust "$AUDIT_DIR/anchors.json"
target/release/fzkml-verify receipt "$AUDIT_DIR/receipt.json" --trust "$AUDIT_DIR/absent-anchors.json"
```

## What the run returned
{: #result}

<div class="table-scroll" tabindex="0" role="region" aria-label="Observed results by step" markdown="1">

| Step | Expected by the guide | Observed on 2026-12-10 |
|---|---|---|
| **1. Reference round** | Exit 0; `weighted_sum` 36, `denominator` 4, `model` 9, `reference_match` true. | Exit 0, with those four values. |
| **2. Verify the receipt** | Exit 0; `"accepted":true` with the same three numbers. | Exit 0; `{"accepted":true,"denominator":4,"model":9,"profile":"pilot-a1",…,"weighted_sum":36}` |
| **3a. Changed receipt** | Exit 3; code `release-certificate-mismatch`. | Exit 3; `{"accepted":false,"code":"release-certificate-mismatch"}` |
| **3b. Missing anchors** | Exit 2; `input-io` and the usage text. | Exit 2; `input-io` and the usage text. |

</div>

Release and run identifiers differ on every run, because proofs and keys are generated afresh. Step 4 of the guide (the export bundle) was not run for this record.
{: .small}
