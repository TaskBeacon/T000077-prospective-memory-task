# CHANGELOG

## Unreleased (2026-12-13)

The export contains ten practice trials and three blocks of 105 trials. Short tests use six practice trials and three blocks of 16. trial_index is zero-based and trial_index_in_block is one-based. A slash on a target counts as pm_hit independently of the lexical decision. pm_completed additionally requires SPACE. continue_timed_out is missing when the slash was not pressed. Short-test sampling matches Python even for sparse samples.


## [v0.1.0] - 2026-07-27

### Added

- Implemented the Brewer et al. (2010) baseline, focal, and nonfocal event-based
  prospective-memory paradigm.
- Added deterministic fixed-position cue scheduling, lexical-decision scoring,
  post-response PM detection, false-alarm measures, and ongoing-task cost fields.
- Added Chinese instructions, QA/simulation profiles, an embedded-figures delay,
  literature mappings, and TAPS v0.2.0 metadata.

### Changed

- Adapted unpublished filler materials with an audited open stimulus pool while
  preserving the published lexicality ratio, targets, casing, and target positions.

### Fixed

- No fixes in the initial release.
