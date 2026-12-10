---
title: Operating-system engineering
program: B
repo: os
order: 2
description: FZKML OS is a Rust-first operating-system project at an early stage. The kernel links and halts, test stubs boot under an emulator, and kernel and hardware results are pending.
lede: "FZKML OS is a Rust-first operating-system project for x86-64. It is at the start: the kernel links and halts, test stubs boot under an emulator, and every kernel and hardware result is still pending."
notes:
  - label: Rule from the readme
    body: A QEMU result is never reported as a hardware result.
  - label: No bare-metal claim
    body: This site makes no statement of hardware compatibility. The repository forbids one without retained evidence.
product:
  path: architecture/#standalone-os
  label: "Architecture: the proposed standalone OS"
---

## Today, emulator, roadmap
{: #stages}

<div class="table-scroll" tabindex="0" role="region" aria-label="Stages of the operating-system program" markdown="1">

| Stage | Status | Evidence at this revision |
|---|---|---|
| **Kernel** | {% include chip.html status="roadmap" %} | A freestanding entry point for `x86_64-unknown-none` that spins in a loop. No boot contract, console or panic output yet. |
| **Emulator harness** | {% include chip.html status="emulator" %} | Four QEMU cases with test-stub payloads: OVMF EFI pass, SeaBIOS boot-sector pass, expected fail, expected timeout. |
| **Verifier probe on a host** | {% include chip.html status="today" %} | Five host-side tests over the shared pilot-a1 fixtures, including wrong-parent and wrong-key proofs. |
| **Kernel on emulator or hardware** | {% include chip.html status="pending" %} | 12 mandatory boot-test rows, every cell pending. Zero kernel evidence records. |

</div>

## Read the files behind each statement
{: #sources}

<div class="table-scroll" tabindex="0" role="region" aria-label="Source files for each statement" markdown="1">

| Statement | File | What to look for |
|---|---|---|
| **The kernel only halts** | {% include src.html repo="os" path="kernel/src/main.rs" %} | `_start` calls `halt()`, which loops on `spin_loop()`. |
| **Stubs boot, with failure and timeout cases** | {% include src.html repo="os" path="tools/ci/os-qemu.sh" %} | Four named cases, each with an expected outcome and an evidence record. |
| **Fixtures are checked on a host** | {% include src.html repo="os" path="tools/porting/verifier-probe/tests/pilot_a1.rs" text="verifier-probe/tests/pilot_a1.rs" %} | `proofs_fail_under_another_parent_or_key` and four further tests. |
| **Kernel and hardware results are pending** | {% include src.html repo="os" path="docs/hardware/test-matrix.md" %} | “Records read: 0”. The file is generated from evidence records and cannot be marked by hand. |
| **Fixtures come from a pinned upstream commit** | {% include src.html repo="os" path="fixtures/pilot-a1/PIN" %} | `commit=780e723…`, `pinned_on=2026-12-07`, `vector_count=8`. |

</div>

## What a pass would mean, when one exists
{: #tiers}

<div class="table-scroll" tabindex="0" role="region" aria-label="Test tiers" markdown="1">

| Tier | Name | What a pass shows |
|---|---|---|
| **T0** | QEMU Q35 | Behaviour on the pinned QEMU version, machine type and firmware, and on nothing else. Never a hardware result. |
| **T1** | Reference board | Behaviour on the named reference board with its recorded firmware. This is the tier a hardware claim cites. |
| **T2** | Other physical machines | Behaviour on one other recorded machine. It widens no claim about any other model. |

</div>

No tier has a kernel record today. Source: {% include src.html repo="os" path="docs/hardware/test-matrix.md" text="test matrix" %}.
{: .small}

## Where this program connects
{: #related}

The [protocol program]({{ '/research/protocol/' | relative_url }}) owns the vectors; this repository imports them at commit `{{ site.data.sources.fixture_pin.short }}` and never regenerates them. [Evidence record FZKML-EV-003]({{ '/evidence/fzkml-ev-003/' | relative_url }}) records the pending matrix.
