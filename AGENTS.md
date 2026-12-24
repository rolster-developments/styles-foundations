# Agent guidelines

## Commits

Every commit subject starts with a gitmoji shortcode, one space, and the
message in English:

```
:sparkles: Add a drawer mode to the navbar
```

- The emoji is the shortcode (`:sparkles:`), never the Unicode glyph, and it
  names the kind of change the commit publishes, chosen from the table below.
- The message is an imperative sentence in English, capitalized, with no
  trailing period and no `feat:` or `fix:` prefix: the emoji already says
  what kind of change it is.
- A commit that also releases a version ends with that version in
  parentheses: `:sparkles: Align the API with react-forms (22.4.0)`.
- The body, when there is one, is a short prose paragraph that explains why
  the change was needed and what it fixes. Trailers go last.

| Emoji                | Use it for                                         |
| -------------------- | -------------------------------------------------- |
| `:sparkles:`         | A new feature or API                               |
| `:bug:`              | A bug fix                                          |
| `:ambulance:`        | A critical hotfix                                  |
| `:boom:`             | A breaking change                                  |
| `:recycle:`          | A refactor that keeps the behaviour                |
| `:zap:`              | A performance improvement                          |
| `:lipstick:`         | Styles, tokens and visual changes                  |
| `:wheelchair:`       | Accessibility                                      |
| `:label:`            | Types only                                         |
| `:art:`              | Formatting and code structure                      |
| `:fire:`             | Removing code, files or dependencies               |
| `:truck:`            | Moving or renaming files                           |
| `:white_check_mark:` | Tests                                              |
| `:memo:`             | Documentation: readme, AGENTS.md, package metadata |
| `:wrench:`           | Configuration: tsconfig, eslint, rollup, scripts   |
| `:package:`          | Packaging: externals, the files list, the tarball  |
| `:arrow_up:`         | Dependency upgrades and lockfile refreshes         |
| `:pushpin:`          | Pinning a dependency to a version                  |
| `:lock:`             | Security: advisories, install scripts              |
| `:bookmark:`         | A version bump with nothing else in it             |
| `:construction:`     | Work in progress                                   |
| `:tada:`             | The first commit of a project                      |

## Branch

All work lands on `main`: commit there directly and push to `origin/main`.
Never create feature branches, worktrees or pull requests for this
repository; when a tool offers to branch first, decline and stay on `main`.

Commit, bump the version or push only when asked to: finishing a change does
not include closing it.

## Typographic fonts

`fonts/<Family>/` holds generated `.woff2` files only. They are never edited,
replaced or committed by hand: the binaries that ship are always the output of
`scripts/fonts-woff2.py`, run through `npm run fonts:build`.

The script reads `fonts-source/<Family>/` (the original binaries in `.ttf`,
`.otf`, `.woff` or `.woff2`, not published because the `files` list in
`package.json` leaves the folder out) and writes `fonts/<Family>/<Name>.woff2`
for each one, subset to the Latin and Latin Extended unicode ranges declared
in the script and compressed with Brotli. It needs `fonttools` and `brotli`
available to `python3`:

```
pip3 install fonttools brotli
npm run fonts:build
```

### Adding a family or a weight

1. Put the original binaries in `fonts-source/<Family>/`, one file per weight,
   named `<Family><Weight>` (`SoraSemibold.ttf`). Never put them in `fonts/`.
2. Run `npm run fonts:build`. It regenerates every family, so unrelated
   `.woff2` files may change by a few bytes; that is expected.
3. For a new family, add `fonts/<family-name>.scss` next to the existing ones:
   one `@font-face` per weight range pointing at `./<Family>/<Name>.woff2` with
   `format('woff2')`, `font-display: swap`, the `--rls-app-font-family`
   override and only the `--rls-<scale>-line-height` tokens that differ from
   the foundations defaults. Then add its row to the assets table of
   `readme.md`.
4. For a changed or added weight of an existing family, update the matching
   `@font-face` in `fonts/<family-name>.scss` and bump its header version and
   date.

### Changing the character coverage

The subset is the `LATIN` and `LATIN_EXT` lists in `scripts/fonts-woff2.py`.
Extending the coverage (Greek, Cyrillic, Vietnamese) means adding the ranges
there and regenerating with `npm run fonts:build`; the originals in
`fonts-source/` keep every glyph, so nothing is lost by regenerating. Never
subset a `.woff2` from `fonts/` again: it already lacks the glyphs outside the
current ranges.

## Color palettes

`scss/foundations/colors.scss` is generated: never edit its values by hand.
`scripts/colors-scss.py`, run through `npm run colors:build`, writes the whole
file from the constants at its top and keeps only the six header lines of the
existing file, so bump the version and date there before running it.

- `APP` holds the eleven greys of the `--rls-app-color-*` scale for `light`,
  `dim` and `dark`, from `950` to `050`, written as literals. Since
  23/Dic/2026 they sit on the Material 3 tones (CIELAB L\*) with the slate hue
  of 270°: light 6 · 10 · 20 · 30 · 40 · 49 · 60 · 80 · 90 · 96 · 100 from
  `950` to `050`, dark 100 · 96 · 92 · 87 · 80 · 60 · 45 · 30 · 22 · 12 · 6,
  and dim is dark with its four surfaces lifted ten tones (16 · 22 · 30 · 38)
  and `400`/`500` at 50 and 62. Dark is no longer a mirror of light: `500`
  reaches 4.5 as text on `050` in the three modes.
- `fixed_roles()` reads the `fixed` family from the `rolster-theme` mixin,
  the one that does not change with `app-theme`, and `FIXED_PAIRS` checks
  `on-fixed` and `on-fixed-variant` at 4.5 on `fixed` and `fixed-dim` once per
  palette.
- `contrast_roles()` reads the `$rolster-contrast-roles` map of `themes.scss`
  (the `medium` and `high` steps per light/dark base) and `LEVEL_MINIMUMS`
  sets the minimum per level: standard and medium 4.5/3, high 7/4.5. The
  check runs the role pairs once per level and mode; `SURFACE_LEVELS` lifts
  `on-surface` and `on-surface-variant` the same way.
- `LAYERS` derives `main-hover`, `main-pressed`, `container-hover` and
  `container-pressed` by mixing the `on-*` role over its surface at
  `STATE_HOVER` (0.08) and `STATE_PRESSED` (0.10), the same `color-mix` that
  `themes.scss` writes; `PAIRS` carries the minimum of each pair, 4.5 for the
  resting surfaces and 3 for the layers. The hover and pressed roles are no
  longer palette steps, so `theme_roles` does not list them.
- `SURFACES` holds the Material 3 surface roles as tones (CIELAB L*) per
  mode; `tone_to_hex` renders them on the slate hue of `app` and
  `surface_block` writes them next to the app scale. `SURFACE_PAIRS` lists the
  text pairs the check verifies at 4.5. Components take a tier plus a
  `--rls-shadow-level-*`from`elevations.scss`; the old `--rls-app-shadow-\*`
  are aliases and should not gain new uses.
- `THEMES` lists the eighteen palettes in file order. `secondary` and
  `tertiary` carry `'scheme'` instead of a hex: `scheme()` derives their base
  from the `600` step of `primary` with the chroma factor and hue rotation of
  `VARIANTS[SCHEME_VARIANT]` (`tonal-spot` by default; `primary()` also scales
  the seed chroma when the variant asks for it), the same rule as
  `generateThemeScheme` in
  react-components, so the two must change together. A palette whose value is
  a single hex is chromatic: the script derives its eleven steps in OKLCH from
  that base, which stays in the ramp as the step whose lightness is nearest
  (`LADDER`), scaling the chroma curve (`CHROMA`) so that step keeps the base
  chroma and clamping to sRGB by reducing chroma only. A palette whose value is
  a list of eleven hexes is achromatic and goes in verbatim; those sit on the
  lightness ladder of the `app` scale, not on `LADDER`.

To change a chromatic palette, change its base hex. To add one, add its tuple
to `THEMES` and the name to `$rolster-themes` and to the `rolster-border-token`
list in `scss/foundations/themes.scss`. `npm run colors:check` exits 1 when
`colors.scss` differs from what the script would write, or when a pair of
theme roles falls below its minimum contrast (4.5 for text, 3 for `accent`);
run it before committing a change to either file. The steps of each role are
read from the `rolster-theme-light`, `-dark` and `-dim` mixins of
`themes.scss`, and the text pairs are the `PAIRS` list of the script.
`body` in `themes.scss` also declares the state values (`--rls-state-*`), the
disabled colors (`--rls-disabled-*`, `on-surface` at 38% and 12%) and the
neutral `--rls-scrim` (black at 32%) that every veil reads instead of the
themed `backdrop` tokens.
`$rolster-theme-defaults` in `themes.scss` assigns `secondary` or `tertiary`
as the default theme of a component class; a component listed there must read
`--rls-theme-*` in its base rule, not only under `[rls-theme]`, or the default
has no visible effect.

`LADDER` and `CHROMA` are the per-step means measured on the thirteen chromatic
palettes that existed before the OKLCH regeneration of 20/Nov/2026; they are
the shared shape of every ramp and should not change without regenerating all
of them.

## Testing local changes in a consumer (react-components)

Never symlink this folder into a consumer's `node_modules`. Vite rewrites the
`url('./Sora/SoraLight.woff2')` references in `fonts/*.scss` to the symlink's
real path, which lies outside the consumer's root, and serves them as
`/@fs/...` 403: the fonts never load. Install a packed copy instead, exactly
what npm would put there:

```
cd styles-foundations && npm run build
npm pack --pack-destination /tmp
rm -rf ../react-components/node_modules/@rolster/styles-foundations
mkdir -p ../react-components/node_modules/@rolster/styles-foundations
tar -xzf /tmp/rolster-styles-foundations-<version>.tgz \
  -C ../react-components/node_modules/@rolster/styles-foundations \
  --strip-components=1
```

The consumer compiles the SCSS from source and now serves fonts and icons from
inside its own root. Repeat the pack after each change you want to see, then
**restart the consumer's Vite**: it does not watch `node_modules`, and
`npm pack` stamps every file with a fixed 1985 mtime, so a reload alone keeps
serving the cached transform. `npm install` in the consumer restores the
published version.

## Icon font

`icons/` is outside this pipeline and keeps its own `.eot`, `.ttf`, `.woff`
and `.svg` binaries exported from the icon tool. Do not run them through the
fonts script.
