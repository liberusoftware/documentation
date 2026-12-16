#!/usr/bin/env python3
"""Synchronize architecture/module-skeleton-repositories.json and modules/skeletons/*.md across all capabilities and presentations."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE_DOC_URL = 'https://github.com/liberusoftware/documentation/blob/main/'

PRESENTATIONS = [
    (
        'laravel-filament',
        'Laravel · Filament',
        '../../guides/presentation/README.md',
        'Laravel 13 + Filament 5 administrative and operational UI adapters. PHP Composer packages installed under `/modules`. New Composer identities omit `module-` while GitHub repositories retain `module-`; existing published manifests remain authoritative.',
        'module-boilerplate-filament',
        lambda base: (f'module-{base}-filament', f'liberusoftware/{base}-filament'),
    ),
    (
        'laravel-inertia-vue',
        'Laravel · Inertia · Vue',
        '../../guides/presentation/INERTIA.md',
        'Laravel routes and sessions with Vue 3 pages over the Inertia 3 protocol (also reused by Laravel Rust and Laravel Go hosts). Independent npm packages.',
        'module-boilerplate-vue-inertia',
        lambda base: (f'module-{base}-vue-inertia', f'@liberusoftware/module-{base}-vue-inertia'),
    ),
    (
        'laravel-inertia-react',
        'Laravel · Inertia · React',
        '../../guides/presentation/INERTIA.md',
        'Laravel routes and sessions with React 19.2 pages over the Inertia 3 protocol (also reused by Laravel Rust and Laravel Go hosts). Independent npm packages.',
        'module-boilerplate-react-inertia',
        lambda base: (f'module-{base}-react-inertia', f'@liberusoftware/module-{base}-react-inertia'),
    ),
    (
        'laravel-rust',
        'Laravel · Rust',
        '../../guides/presentation/LARAVEL-RUST.md',
        'Full-stack Rust (Axum/Tokio/SQLx) capability crates (`liberu-{capability}`) exposing domain logic, migrations, policies, Inertia 3 server handlers, and optional `/api/v1` parity, reusing Liberu\'s React/Vue Inertia frontend packages.',
        'module-boilerplate-laravel-rust',
        lambda base: (f'module-{base}-laravel-rust', f'liberu-{base}'),
    ),
    (
        'laravel-go',
        'Laravel · Go',
        '../../guides/presentation/LARAVEL-GO.md',
        'Full-stack Go (`net/http`/Chi/pgx) capability modules (`github.com/liberusoftware/module-{capability}-laravel-go`) exposing domain logic, embedded migrations, policies, Inertia 3 server handlers, and optional `/api/v1` parity, reusing Liberu\'s React/Vue Inertia frontend packages.',
        'module-boilerplate-laravel-go',
        lambda base: (f'module-{base}-laravel-go', f'github.com/liberusoftware/module-{base}-laravel-go'),
    ),
    (
        'nuxt-vue',
        'Nuxt · Vue',
        '../../guides/presentation/NUXT.md',
        'Independent Nuxt 4 + Vue 3 adapters consuming `project-{product}-laravel-api` with actor- and tenant-scoped SSR cache isolation. Independent npm packages.',
        'module-boilerplate-nuxt',
        lambda base: (f'module-{base}-nuxt', f'@liberusoftware/module-{base}-nuxt'),
    ),
    (
        'next-react',
        'Next.js · React',
        '../../guides/presentation/NEXTJS.md',
        'Independent Next.js App Router + React 19.2 adapters consuming `project-{product}-laravel-api` with explicit Server/Client boundaries. Independent npm packages.',
        'module-boilerplate-nextjs',
        lambda base: (f'module-{base}-nextjs', f'@liberusoftware/module-{base}-nextjs'),
    ),
    (
        'mobile-react',
        'React Native · Expo',
        '../../guides/presentation/REACT-NATIVE.md',
        'Native iOS/Android React Native + Expo adapters consuming `project-{product}-laravel-api` with SecureStore credentials and explicit offline recovery. Independent npm packages.',
        'module-boilerplate-react-native',
        lambda base: (f'module-{base}-react-native', f'@liberusoftware/module-{base}-react-native'),
    ),
    (
        'mobile-flutter',
        'Flutter · Mobile',
        '../../guides/presentation/FLUTTER.md',
        'Native iOS/Android Flutter/Dart adapters consuming `project-{product}-laravel-api` with typed Dart DTOs and platform-secure credentials. Dart/pub packages.',
        'module-boilerplate-flutter',
        lambda base: (f'module-{base}-flutter', f'module_{base.replace("-", "_")}_flutter'),
    ),
    (
        'dart-desktop',
        'Dart · Desktop',
        '../../guides/presentation/DART.md',
        'Dedicated Linux/macOS/Windows Flutter desktop adapters consuming `project-{product}-laravel-api` with keyboard focus, multi-window safety, and authorized print/export. Dart/pub packages.',
        'module-boilerplate-dart-desktop',
        lambda base: (f'module-{base}-dart-desktop', f'module_{base.replace("-", "_")}_dart_desktop'),
    ),
    (
        'dart-mobile',
        'Dart · Mobile',
        '../../guides/presentation/DART.md',
        'Dedicated iOS/Android Dart mobile adapters consuming `project-{product}-laravel-api` with independent release identity and store packaging. Dart/pub packages.',
        'module-boilerplate-dart-mobile',
        lambda base: (f'module-{base}-dart-mobile', f'module_{base.replace("-", "_")}_dart_mobile'),
    ),
]


def capability_base(cap_key: str, existing_repos: dict[tuple[str, str], dict]) -> str:
    # Preserve any existing hash-disambiguated slug (e.g. colliding Liberu platform identities)
    for pres, suffix in (('next-react', '-nextjs'), ('laravel-filament', '-filament')):
        rec = existing_repos.get((cap_key, pres))
        if rec:
            repo = rec['repository']
            if repo.startswith('module-') and repo.endswith(suffix):
                return repo[len('module-'):-len(suffix)]
    if cap_key.startswith('planned:boilerplate:'):
        return cap_key.split(':', 2)[2]
    if cap_key.startswith('planned:'):
        _, project, stem = cap_key.split(':', 2)
        if stem.startswith(project + '-'):
            return stem
        return f'{project}-{stem}'
    return cap_key.split('/')[-1].removeprefix('module-')


def title_from_doc(rel_path: str, fallback: str) -> str:
    p = ROOT / rel_path
    if p.is_file():
        first = p.read_text().splitlines()[0].removeprefix('# ')
        for suffix in (': Next.js presentation plan', ': shared Next.js adapter', ' — Next.js presentation plan'):
            if first.endswith(suffix):
                return first[:-len(suffix)].strip()
        if ': ' in first:
            return first.split(': ', 1)[1].strip()
        return first.strip()
    return fallback.replace('-', ' ').title()


def state_label(state: str, review_required: bool) -> str:
    labels = {
        'published': 'Published skeleton',
        'verified-existing': 'Verified existing source',
        'planned': 'Planned skeleton',
        'publish-error': 'Publish error (retry required)',
    }
    base = labels.get(state, state)
    return f'{base} (identity review required)' if review_required else base


def main():
    skel_path = ROOT / 'architecture/module-skeleton-repositories.json'
    existing = json.loads(skel_path.read_text())
    nextjs_groups = json.loads((ROOT / 'architecture/nextjs-adapter-plans.json').read_text())['groups']

    cap_map = {c['key']: c for c in existing['capabilities']}
    repo_map = {(r['capabilityKey'], r['presentation']): r for r in existing['repositories']}

    # Ensure every Next.js group is represented in cap_map (preserving liberusoftware/music-* keys)
    for raw_key, group in sorted(nextjs_groups.items()):
        cap_key = raw_key
        if raw_key.startswith('planned:music:'):
            stem = raw_key.split(':', 2)[2]
            cap_key = f'liberusoftware/music-{stem}'
        if cap_key not in cap_map:
            cap_map[cap_key] = {
                'key': cap_key,
                'title': title_from_doc(group['home'], raw_key.split(':')[-1]),
                'home': group['home'],
                'reviewRequired': bool(group.get('source_identity_review_required', False)),
                'consumers': group['consumers'],
            }
        else:
            # Refresh home/consumers while preserving existing key/title/reviewRequired
            cap_map[cap_key]['home'] = group['home']
            cap_map[cap_key]['consumers'] = group['consumers']

    capabilities = sorted(cap_map.values(), key=lambda c: c['key'])

    # Ensure every (capability, presentation) slot exists, preserving all existing records untouched
    repositories = []
    for pres_key, _, _, _, foundation, namer in PRESENTATIONS:
        for cap in capabilities:
            cap_key = cap['key']
            rec = repo_map.get((cap_key, pres_key))
            if rec is None:
                base = capability_base(cap_key, repo_map)
                repo_name, pkg_id = namer(base)
                rec = {
                    'repository': repo_name,
                    'presentation': pres_key,
                    'capabilityKey': cap_key,
                    'intendedPackageIdentity': pkg_id,
                    'observedPackageIdentity': None,
                    'foundation': foundation,
                    'state': 'planned',
                    'verifiedCommit': None,
                    'identityReviewRequired': bool(cap.get('reviewRequired', False)),
                }
            repositories.append(rec)

    payload = {
        'capabilityCount': len(capabilities),
        'presentationCount': len(PRESENTATIONS),
        'repositoryCount': len(repositories),
        'capabilities': capabilities,
        'repositories': repositories,
    }
    skel_path.write_text(json.dumps(payload, indent=2) + '\n')

    # Write per-presentation markdown catalogs and README.md
    out_dir = ROOT / 'modules/skeletons'
    out_dir.mkdir(parents=True, exist_ok=True)
    by_pres = {}
    for rec in repositories:
        by_pres.setdefault(rec['presentation'], []).append(rec)

    summary_rows = []
    total_published = 0
    total_verified = 0
    total_planned = 0
    total_other = 0

    for pres_key, label, guide_link, intro, foundation, _ in PRESENTATIONS:
        rows = sorted(by_pres.get(pres_key, []), key=lambda r: r['capabilityKey'])
        pub = sum(1 for r in rows if r['state'] == 'published')
        ver = sum(1 for r in rows if r['state'] == 'verified-existing')
        pln = sum(1 for r in rows if r['state'] == 'planned')
        oth = len(rows) - pub - ver - pln
        total_published += pub
        total_verified += ver
        total_planned += pln
        total_other += oth
        summary_rows.append(
            f'| {label} | [{len(rows)} capabilities]({pres_key}.md) | {pub} | {ver} | {pln} | {oth} |'
        )
        lines = [
            f'# {label} capability repositories',
            '',
            f'[All presentation catalogs](README.md) · [Project application catalog](../../projects/REPOSITORIES.md) · [Layer initialization guide]({guide_link})',
            '',
            intro + ' Repository names and registry identities are separate; an existing implementation keeps its actual manifest identity. Planned and skeleton entries are prerelease foundations, not implemented feature parity.',
            '',
            '| Capability/source group | Repository | Package identity (actual where observed) | State |',
            '| --- | --- | --- | --- |',
        ]
        for r in rows:
            cap = cap_map[r['capabilityKey']]
            doc_url = BASE_DOC_URL + cap['home']
            repo_cell = (
                f'[{r["repository"]}](https://github.com/liberusoftware/{r["repository"]})'
                if r['state'] in ('published', 'verified-existing')
                else f'`{r["repository"]}`'
            )
            pkg = r['observedPackageIdentity'] or r['intendedPackageIdentity']
            st = state_label(r['state'], r.get('identityReviewRequired', False))
            lines.append(f'| [{cap["title"]}]({doc_url}) · `{r["capabilityKey"]}` | {repo_cell} | `{pkg}` | {st} |')
        (out_dir / f'{pres_key}.md').write_text('\n'.join(lines) + '\n')

    readme_lines = [
        '# Capability module repositories',
        '',
        f'Applications use `project-`; independent reusable packages use `module-`. This catalog maps **{len(capabilities)} documented capability/source groups** across **{len(PRESENTATIONS)} presentations** (including full-stack **Laravel Rust** and **Laravel Go**, which reuse Liberu\'s Inertia 3 React/Vue frontend packages). Documented aliases share their canonical capability home; distinct source identities and naming conflicts remain explicit instead of being silently merged.',
        '',
        f'The complete matrix contains **{len(repositories):,} module repository slots**: **{total_published:,} published skeletons**, **{total_verified:,} verified existing source repositories**, **{total_planned:,} planned skeletons** (including newly aligned Boilerplate/payment/passkey/affiliate/referral/catering capabilities and the new Laravel Rust and Laravel Go layers), and **{total_other} publish-error slots** requiring retry. A repository link appears only after remote publication or an existing-source check; planned and unverified names remain plain text.',
        '',
        '| Presentation | Catalog | Published skeletons | Verified existing source | Planned skeletons | Publish errors |',
        '| --- | --- | ---: | ---: | ---: | ---: |',
        *summary_rows,
        '',
        '## Use and verify',
        '',
        'Start a capability package from its matching [module foundation](../../projects/REPOSITORIES.md#reusable-module-foundations). Follow the package README, `AGENTS.md`, public owner contracts and the layer runbook. PHP packages use Composer; JavaScript/TypeScript libraries use npm; Dart/Flutter packages use pub metadata; Laravel Rust crates use Cargo; Laravel Go modules use Go modules. Keep application navigation, session integration, platform identity and deployment outside reusable capability code.',
        '',
        'Each new package records its exact source/plan key and foundation commit in `module-skeleton.json`. Type/source checks and clean-consumer template checks cover the package setup; they do not establish authorization behavior, API compatibility, physical-device behavior or signed releases. Existing source repositories retain their implementations and actual package identities. Recheck current manifests and releases before adoption.',
        '',
        'The [machine-readable snapshot](../../architecture/module-skeleton-repositories.json) records the same matrix and verified publication state. Regenerate these catalogs with `python3 tools/sync_skeleton_catalogs.py` after updating source mappings or Next.js ownership groups.',
        '',
    ]
    (out_dir / 'README.md').write_text('\n'.join(readme_lines))
    print(
        f'Synchronized {len(capabilities)} capabilities x {len(PRESENTATIONS)} presentations = {len(repositories)} slots '
        f'(published={total_published}, verified={total_verified}, planned={total_planned}, errors={total_other}).'
    )


if __name__ == '__main__':
    main()
