# State

## Goal and current result

Speck Next 7.5.0 is independently accepted and ready for release publication. Existing `state.md` and `map.md` records are reconciled in place when delivered work completes, supersedes, or redirects tracked items, repository overrides (`AGENTS.override.md`) and host agents coexist without waiving active-record maintenance, and `bin/speck-next.js` preserves delimited Next.js managed blocks in `AGENTS.md` across `install` and `upgrade`. [Scope and checks](work/active-records-7.5.md).

## Evidence and limits

All 35 deterministic checks pass locally (`bash devsuite/run.sh`): nine surface controls, fourteen toolkit controls and twelve installer/upgrade checks, including source and `npm pack` verification of Next.js managed-block preservation, symlink localization, staging-race refusal and malformed-marker refusal. Independent fresh-context review accepted the repaired delta across 98 adversarial scenarios ([review record](docs/reviews/active-records-7.5.md)). Installed surface: 51,458 bytes across nineteen canonical regular files plus marker, five skills and one discovery link. Instruction changes remain guidance rather than a guarantee of autonomous model behavior across every future session.

## Next action

Publish `v7.5.0` on GitHub, verify hosted release checks and tagged `npx -y github:Keegil/speck-next#v7.5.0 upgrade` in adopter repositories.
