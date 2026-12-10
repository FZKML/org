---
title: Protocol research
program: A
repo: protocol
order: 1
description: What a verifier can establish about one federated round, for a deliberately small case on synthetic inputs, and what stays outside the proof.
lede: What can a verifier establish about one federated round? The protocol program answers for a deliberately small case, on synthetic inputs, and records what stays outside the proof.
notes:
  - label: Status
    body: Hosted research on synthetic inputs. Not externally audited.
  - label: Who supplies the keys
    body: Trust anchors (authority, issuer and recipient verifying keys) come from the operator of the run.
product:
  path: architecture/#hosted-protocol
  label: "Architecture: the hosted protocol"
---

## What exists at this revision
{: #implemented}

<div class="table-scroll" tabindex="0" role="region" aria-label="Implemented components" markdown="1">

| Component | What it does | Limit stated in the source | Source |
|---|---|---|---|
| **Local Groth16 candidate** | A local randomized Groth16 setup and proof for the tiny scenario, on BN254 with arkworks. | All tiny-scenario inputs are public. The setup is local, not a ceremony. | {% include src.html repo="protocol" path="crates/fzkml-core/src/proof.rs" text="proof.rs" %} |
| **Private-witness transition** | A separate relation in which weight, features and labels are private witnesses bound by SHA-256 commitments. | Bounded conformance on 261 shared and 32 generated cases. Not a proof of circuit soundness. | {% include src.html repo="protocol" path="docs/PRIVATE-TRANSITION.md" text="PRIVATE-TRANSITION.md" %} |
| **Receipt verifier** | `fzkml-verify` accepts a receipt, or a chain of two receipts, together with trust anchors supplied by the operator. | Acceptance shows consistency with those anchors, not that the anchors are the right ones. | {% include src.html repo="protocol" path="crates/fzkml-core/src/bin/fzkml-verify.rs" text="fzkml-verify.rs" %} |
| **Auditor guide** | Says who provides the keys and which checks an outside reviewer can run from a clean machine. | One auditor is not an audit. Nothing in the guide is a security review. | {% include src.html repo="protocol" path="docs/AUDITOR-GUIDE-PILOT-A1.md" text="AUDITOR-GUIDE-PILOT-A1.md" %} |
| **Pilot-a1 vectors** | Eight contribution-envelope vectors, seven checked in, with expected rejection codes. | Randomized proofs; synthetic fixture values; public keys only. | {% include src.html repo="protocol" path="specs/vectors/pilot-a1/manifest.json" text="manifest.json" %} |

</div>

## Verify a receipt, then watch it reject a change
{: #run}

From a clean checkout of the audited revision, with the pinned Rust toolchain:

```
cargo build --release --locked -p fzkml-core --bin fzkml-verify
target/release/fzkml-verify receipt receipt.json --trust anchors.json
target/release/fzkml-verify receipt --chain receipt-1.json receipt-2.json --trust anchors.json
```

<div class="table-scroll" tabindex="0" role="region" aria-label="Verifier exit codes" markdown="1">

| Exit code | Meaning |
|---|---|
| `0` | Accepted. |
| `3` | Rejected. The message names a registry code or the offending path. |
| `2` | Usage or input/output error, for example a missing trust-anchor file. No verdict. |

</div>

The {% include src.html repo="protocol" path="docs/AUDITOR-GUIDE-PILOT-A1.md" text="auditor guide" %} walks through producing a synthetic receipt, verifying it, and confirming that a receipt with one changed value is rejected. [Evidence record FZKML-EV-002]({{ '/evidence/fzkml-ev-002/' | relative_url }}) shows one run of those steps.

## What a passing verification does not show
{: #limits}

<div class="grid" style="--min: 250px">
<div class="card"><div>{% include chip.html status="not_established" %}</div><h3>History from one authority</h3><p>Released history comes from a single trusted SQLite authority, not distributed consensus. A verifier cannot detect that authority forking or rolling back.</p></div>
<div class="card"><div>{% include chip.html status="not_established" %}</div><h3>Operator-run setup</h3><p>The Groth16 setup is run locally by the operator. Whoever ran it could forge proofs.</p></div>
<div class="card"><div>{% include chip.html status="not_established" %}</div><h3>Input truthfulness</h3><p>Data provenance and truthfulness are outside the relation. A client can prove an allowed transition on adversarial but in-range inputs.</p></div>
<div class="card"><div>{% include chip.html status="not_established" %}</div><h3>One shared Rust core</h3><p>Prover and verifier share one implementation. A bug common to both is not detected by verification.</p></div>
</div>

Also untested: training-data privacy, reviewed cryptographic soundness, scalability, robustness and learning utility. Sources: {% include src.html repo="protocol" path="docs/AUDITOR-GUIDE-PILOT-A1.md" text="auditor guide, “Not established by verification”" %} and the {% include src.html repo="protocol" path="docs/CHARTER.md" text="charter" %}.
{: .small}

## Where this program connects
{: #related}

[Evidence record FZKML-EV-001]({{ '/evidence/fzkml-ev-001/' | relative_url }}) checks the vector set. The [operating-system program]({{ '/research/os/' | relative_url }}) consumes it at a pinned commit, and the protocol repository does not depend on the operating system.
