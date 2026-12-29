# Documentation quality audit

**Status:** Historical baseline plus remediation record  
**Machine-readable snapshot:** [DOCUMENTATION-AUDIT.json](DOCUMENTATION-AUDIT.json)  
**Last reviewed:** 2026-12-29

## Scope and interpretation

The JSON snapshot preserves the original generated coverage report for 16 projects. It is retained for reproducibility, not presented as a current or complete quality verdict. The original snapshot omitted Banking, Healthcare and Music Label; those products are now included in the project and user-guide indexes. The retained counts describe directory/document coverage only and do not prove semantic completeness, runtime parity, source implementation, release availability or rendered navigation.

## Findings from the supplied repository assessment

| Area | Baseline finding | Remediation |
| --- | --- | --- |
| Local links | 384,133 local file links checked; no missing targets | Retain existing file-link validation and extend it to anchors and reference links. |
| Heading anchors | 97 broken heading anchors | Restore stable repository-catalog and source-map anchors; the checker now reports broken Markdown/HTML anchors. |
| Project navigation | Root and user-guide indexes omitted Banking, Healthcare and Music Label; repository table omitted seven projects | Add missing product rows and end-user guide landing pages; extend the repository catalog. |
| Dart coverage | Dart desktop/mobile had no dedicated architecture standard | Add the Dart standard and separate desktop/mobile architecture requirements. |
| Project architecture | Banking and Music Label architecture documents were summaries | Expand bounded contexts, lifecycle, API, persistence, security, reliability and verification contracts. |
| Audit format | This Markdown file contained raw JSON | Move the machine-readable snapshot to JSON and provide this human-readable summary. |
| Generated module prose | Repeated generic checklists and mechanically interpolated feature matrices | Canonicalize shared rules in [module architecture](MODULES.md); per-module specifications should carry evidence-backed schemas, transitions, commands, events and adapter contracts. |
| Technology implementation claims | Provisioned Rust/Go/Dart repositories do not consistently contain product source | See the [source-verified technology inventory](TECHNOLOGY-IMPLEMENTATION-STATUS.md); distinguish README-only hosts, scaffolds, module skeletons and verified implementations. |

## Validation

Run the repository checker from the repository root:

~~~bash
python3 tools/check_documentation.py --report /tmp/documentation-link-report.json
~~~

The checker validates local inline and reference-style file targets, Markdown heading slugs, explicit HTML anchors, and preservation of the Ecommerce catalogue. It does not test external URL availability, rendered site behavior, source-code correctness or semantic completeness.

## Validation results from the remediation branch

GitHub Actions ran the enhanced checker against the complete PR checkout after adapter-plan generation:

| Metric | Result |
| --- | ---: |
| Markdown files scanned | 26,181 |
| Local file links checked | 382,796 |
| Heading anchors checked | 34,017 |
| Missing local targets | 0 |
| Broken heading anchors | 0 |
| Broken reference definitions | 0 |
| Removed Ecommerce baseline files | 0 |

The initial full run exposed two missing Boilerplate host indexes and one false-positive anchor caused by collapsing the double hyphen produced by an em dash. The two indexes were added and the slugger was corrected to preserve repeated spaces as GitHub heading slugs do. The subsequent run passed.

The core-module boilerplate tool matched **1,338** exact generic DDD/Laravel/security sections across 14 source-mapped project scopes. Eight representative files across different products were inspected; all matched the exact three-heading/nine-bullet fingerprint. The tool then applied the replacement to all 1,338 matches. A further 1,497 core files did not match the strict fingerprint and were left unchanged.

The source-evidence generator enriched **18,694** module documents across the technologies and source-mapped projects, including per-module Laravel Rust, Laravel Go, Dart Desktop and Dart Mobile adapter plans. Each generated adapter plan distinguishes observed Laravel/PHP domain evidence from the unimplemented host adapter. A post-generation checker pass also succeeded: 26,181 Markdown files, 382,796 local links and 34,017 heading anchors, with zero reported failures.

The [technology implementation inventory](TECHNOLOGY-IMPLEMENTATION-STATUS.md) records the repository-level limitations: 17 of 18 product Rust hosts and 17 of 18 Go hosts are README-only; Dart has 16 host scaffolds and three README-only repositories in each of Desktop and Mobile. Banking, Healthcare and Music Label remain outside the source-design mapping and their inspected Laravel API/Filament repositories are README-only. These are implementation gaps, not documentation defects that can be solved by inventing source evidence.

## Remaining quality work

- Keep the full link/anchor checker in CI; the complete PR checkout now passes with zero missing targets, broken anchors or broken reference definitions.
- Reconcile the full 20,375-file inventory against current Git state; do not use the retained 16-project JSON as a current count.
- Provision actual product-specific Rust/Go/Dart source and tests for the README-only/scaffold hosts identified in the [technology inventory](TECHNOLOGY-IMPLEMENTATION-STATUS.md).
- Run `python3 tools/compact_module_specs.py` as a dry-run, review its exact-match candidates, then use `--apply` only after reviewing the list; it compacts the fingerprinted generic DDD/Laravel/security checklist in core specs without touching capability-specific sections.
- Keep `tools/build_technology_module_plans.py` as the source of future generated plans; it now emits declared capability lists and source evidence instead of generic feature-interpolated matrices.
- Re-run source mapping, module fence, schema, API example and Ecommerce preservation checks before release.
