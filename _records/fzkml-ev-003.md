---
record_id: FZKML-EV-003
order: 3
title: "Operating-system test matrix: no kernel record exists yet."
description: A record of an absence. The generated test matrix for FZKML OS reads zero kernel evidence records, and all 12 mandatory boot-test rows are pending.
summary: This entry records the absence of a result. The generated test matrix for FZKML OS reads zero evidence records, so every cell for the kernel, on the emulator and on hardware, is pending.
status: pending
synthetic: false
repo: os
checked_on: 2026-12-10
environment: 2026-12-10, read from the repository at the cited revision. Nothing was executed.
claim: None. No kernel behaviour, on an emulator or on hardware, is claimed.
checked: The generated matrix reads zero evidence records. All 12 mandatory boot-test rows are pending in every applicable column.
assumptions: The matrix is generated in CI from evidence records and cannot be edited by hand. Test-stub records never fill a cell.
not_established:
  - That the kernel boots under QEMU. Only harness test stubs boot.
  - That anything runs on physical hardware. No physical record exists.
  - Any performance figure. Budgets are set only after a baseline exists.
limits_note: This record will change when a kernel evidence record is committed under evidence/ in the operating-system repository.
sources:
  - { repo: os, path: docs/hardware/test-matrix.md, note: "the generated matrix; see “Records cited”" }
  - { repo: os, path: evidence/README.md, note: "how records are stored and when one fills a cell" }
  - { repo: os, path: kernel/src/main.rs, note: "the kernel entry point, which halts" }
  - { repo: os, path: tools/ci/os-qemu.sh, note: "the four test-stub cases the harness runs" }
slip:
  label: TEST MATRIX READING
  status: PENDING &middot; NO RESULT
  recorded: Read from the generated test matrix at fzkml-os@de44e1d on 2026-12-10. Nothing was executed.
  command: grep -n "Records read" docs/hardware/test-matrix.md
  rows:
    - { k: records read, v: "0", strong: true }
    - { k: mandatory boot-test rows, v: "12" }
    - { k: cells with a kernel result, v: "0", strong: true, ref: 1 }
    - { k: hardware records, v: "0", ref: 2 }
  result_label: status
  result: pending &middot; no result
  notes:
    - Test-stub runs never fill a cell.
    - A QEMU result is never reported as a hardware result.
product:
  path: status/
  label: "Status by revision"
---

## Read it yourself
{: #reproduce}

```
git clone https://github.com/FZKML/fzkml-os && cd fzkml-os
git checkout {{ site.data.sources.os.rev }}
grep -n "Records read" docs/hardware/test-matrix.md
ls evidence/
```

Expected: `Records read: 0 (0 test-stub, not counted).` and an `evidence/` directory that holds only its readme.

## What the three tiers would mean
{: #tiers}

A pass at T0 would show behaviour on the pinned QEMU version and firmware only. T1 is the named reference board, the tier a hardware claim cites. T2 is any other recorded machine. A QEMU result is never reported as a hardware result. The [operating-system program]({{ '/research/os/' | relative_url }}) page gives the full table.
