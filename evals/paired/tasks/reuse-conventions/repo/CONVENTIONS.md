# Project conventions

## Identifiers and slugs

- Every public identifier (slugs, handles, file keys) MUST be produced by
  `textutils.normalize_identifier`. Do not hand-roll normalisation: search and
  the importer rely on both sides using the same function.
- Slugs are at most 40 characters. Cut at a word boundary where possible and
  never leave a trailing hyphen.
- An identifier can never be empty. A title that normalises to nothing gets the
  slug `untitled`.
