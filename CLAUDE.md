# Instructions for Claude in this repository

## Read first

- Read `docs/ROADMAP.md` before you start work. It is the agreed plan.
- Use the words in its "Words used" table with exactly those meanings.
- Keep the "Words used" and "Output columns" tables the same in all documents.

## Writing style

- Write in Simplified Technical English (ASD-STE100).
- Keep sentences under 20 words. Use one idea in each sentence.
- Define each technical word the first time you use it.

## Publish safety (the repository is public)

- Never commit real data, company names, project names, deposit names or hole IDs.
- Never commit real ioGAS diagrams, `.lfcalc` files or Leapfrog projects.
- Real files stay in `private/`. Git ignores that folder.
- Tests and examples use made-up data only, in `tests/fixtures/` or `examples/`.
- Show the full list of changed files to the user before each push.

## Disclaimers

- geomodcalc is not made, supported or approved by Seequent or Bentley Systems.
- Do not put "Leapfrog" or "ioGAS" in package names, module names or logos.
- Every generated output file must include the short disclaimer (see `docs/ROADMAP.md`, section 9).
