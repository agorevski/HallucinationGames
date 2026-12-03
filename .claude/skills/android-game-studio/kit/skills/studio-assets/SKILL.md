---
name: studio-assets
description: Asset provenance and originality rules for the Android game - the asset ledger format, allowed sources (procedural, audited CC0/CC-BY, creator-supplied, commissioned, generated with review), attribution, import naming/scale, and checks that no reference game's characters, names, music, art, branding or real person's likeness is copied. Use when creating, importing, generating, replacing or reviewing any art, audio, font, text or store-listing asset.
---

# Assets: provenance and originality

Every shipped file that isn't code needs a ledger entry before it is merged. No entry means it isn't shippable.

## Ledger

Use `docs/studio/ASSETS.md`, or the project's existing ledger. One row per file or tight family:

| File/path | Type | Source (made here / pack URL / creator / commissioned / generated) | Creator & licence or terms | Attribution text required | Modifications | Added in revision | Reviewed by |
|---|---|---|---|---|---|---|---|

Keep a matching `CREDITS` or in-game attributions screen if any licence requires attribution. Fonts count, because desktop font licences often exclude app embedding. Sound effects and music count. Store icons, feature graphics and screenshots count too.

## Allowed sources, in order of preference

1. **Procedural or script-generated** art, vectors, shaders or synthesized sound, with the script committed.
2. **Audited CC0 or CC-BY packs.** Record the exact URL, licence version and download date, and check that the licence covers commercial app distribution. Avoid NC (non-commercial) and ND (no-derivatives) licences unless the owner approves.
3. **Creator-supplied or commissioned** work, with the owner-confirmed rights noted. Don't ask for contracts in chat; record "owner confirmed" and the date.
4. **Generated assets** (AI or otherwise). Record the tool, the date, and that the terms permit this use. Review for resemblance to protected characters or styles, as in rule 2 below. Generated content still needs provenance.

## Originality rules (S1 if broken)

1. **No reference-game identity.** Don't copy, trace or closely imitate a reference game's names, characters, character designs, music, sound signatures, UI layouts, logos or level layouts. Genre mechanics are fine; distinctive expression is not.
2. **No real person's identity.** No real person's name, likeness, voice or persona, celebrity or otherwise, without an owner-held licence. "In the style of" prompts that target a specific living artist or a franchise need lead approval.
3. **No trademarks** in the title, store listing, keywords or screenshots without rights.
4. **Flag, don't decide.** If something looks close, flag it to the lead with the asset and the resemblance. Don't make a legal call yourself.

## Import conventions

- Use consistent naming (`category_subject_variant@scale.ext`), units, pivots and scale. Use compression formats appropriate to Android.
- Keep a source and editable version next to exported runtime assets when licensing allows.
- Replace prototype shapes and placeholder audio before a slice is called finished. List any remaining placeholders in your report.

## Return to the lead

Return:

- the files added or changed
- the ledger rows
- any attribution text to display
- anything flagged under the originality rules
- any asset you couldn't source cleanly, with suggested alternatives
