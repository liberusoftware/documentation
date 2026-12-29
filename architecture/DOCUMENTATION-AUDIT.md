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

## Remaining quality work

- Run the checker against the complete checkout and resolve every reported broken target, heading anchor and reference definition.
- Reconcile the full 20,375-file inventory against current Git state; do not use the retained 16-project JSON as a current count.
- Align all project adapter directories with actual repository provisioning. Mark planned adapters as planned and never imply that an index page proves an implementation exists.
- Run `python3 tools/compact_module_specs.py` as a dry-run, review its exact-match candidates, then use `--apply` only after reviewing the list; it compacts the fingerprinted generic DDD/Laravel/security checklist in core/API specs without touching capability-specific sections.
- Keep `tools/build_technology_module_plans.py` as the source of future generated plans; it now emits declared capability lists and source evidence instead of generic feature-interpolated matrices.
- Re-run source mapping, module fence, schema, API example and Ecommerce preservation checks before release.
