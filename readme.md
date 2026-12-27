# Rolster Styles Foundations

Front-end style pack to develop responsive and mobile projects on the web with Rolster.

## Installation

```
npm i @rolster/styles-foundations
```

## Features

This package ships only CSS: there is no TypeScript API. It provides the design
tokens, the normalize layer, the layout utilities and the component styles that
`@rolster/react-components` and `@rolster/angular-components` render against.
Every entry point is available twice — as the compiled CSS under `dist/` and as
the Sass source under `scss/` — so a project can either import the stylesheet
or `@use` the source and reuse its mixins.

### Entry points

| Entry                                                | Sass source                              | Compiled CSS                      | Provides                                                                    |
| ---------------------------------------------------- | ---------------------------------------- | --------------------------------- | --------------------------------------------------------------------------- |
| `@rolster/styles-foundations`                        | `scss/styles.scss`                       | `dist/styles.css`                 | foundations (tokens, themes, responsives) and utilities (normalize, layout) |
| `@rolster/styles-foundations/components`             | `scss/components/index.scss`             | `dist/components.css`             | the structural styles of every atom, molecule and organism                  |
| `@rolster/styles-foundations/design-system-bordered` | `scss/design-system-bordered/index.scss` | `dist/design-system-bordered.css` | the bordered skin of the components                                         |
| `@rolster/styles-foundations/design-system-filled`   | `scss/design-system-filled/index.scss`   | `dist/design-system-filled.css`   | the filled skin of the components                                           |
| `@rolster/styles-foundations/design-system-gradient` | `scss/design-system-gradient/index.scss` | `dist/design-system-gradient.css` | the gradient skin of the components                                         |
| `@rolster/styles-foundations/design-system-rome`     | `scss/design-system-rome/index.scss`     | `dist/design-system-rome.css`     | the Rome skin of the components, after the Rome dashboard UI kit            |
| `@rolster/styles-foundations/scss/*`                 | any file under `scss/`                   | —                                 | direct access to a single partial, to reuse its mixins                      |
| `@rolster/styles-foundations/fonts/*`                | any file under `fonts/`                  | —                                 | a font family declaration and its binaries                                  |
| `@rolster/styles-foundations/icons/*`                | any file under `icons/`                  | —                                 | the icon font declaration and its binaries                                  |

Each entry declares three conditions: `sass` resolves the `scss/` source,
while `style` and `default` resolve the compiled CSS. A Sass build therefore
gets the source and a JavaScript bundler gets the stylesheet, with the same
specifier:

```scss
// Sass: resolves scss/styles.scss and scss/components/index.scss
@use '@rolster/styles-foundations';
@use '@rolster/styles-foundations/components';
```

```typescript
// Bundler: resolves dist/styles.css and dist/components.css
import '@rolster/styles-foundations';
import '@rolster/styles-foundations/components';
```

The `./scss/*`, `./fonts/*` and `./icons/*` passthroughs expose the source tree
and the assets, so a project can reach a single partial, a font or the icon
font:

```scss
@use '@rolster/styles-foundations/scss/foundations/helpers' as helpers;
@use '@rolster/styles-foundations/scss/utilities/layout' as layout;
@use '@rolster/styles-foundations/fonts/poppins';
@use '@rolster/styles-foundations/icons/rolster-icons';
```

The bare specifier is resolved by the bundler (Vite, webpack `sass-loader`,
the Angular CLI). Running `sass` on its own does not resolve `node_modules`,
so there the same entries are reached with the `pkg:` scheme and the Node
package importer:

```
sass --pkg-importer=node styles.scss styles.css
```

```scss
@use 'pkg:@rolster/styles-foundations';
@use 'pkg:@rolster/styles-foundations/components';
```

The root entry is always required: the component and design system entries
consume the tokens it declares. Variants of the compiled output — the minified
`dist/*.min.css` and the right-to-left `dist/styles.rtl.css` — are published
but not listed in the exports map, so they must be referenced by their path
inside `node_modules`.

### Design systems

A design system is a skin over the component styles. Its whole stylesheet is
nested inside a wrapper class, so importing it changes nothing until that class
is present on an ancestor:

| Entry                      | Wrapper class                 |
| -------------------------- | ----------------------------- |
| `./design-system-bordered` | `.rls-design-system-bordered` |
| `./design-system-filled`   | `.rls-design-system-filled`   |
| `./design-system-gradient` | `.rls-design-system-gradient` |
| `./design-system-rome`     | `.rls-design-system-rome`     |

`bordered` and `filled` are complete skins; `gradient` only restyles a subset
(avatar, button, button action, check box, progress bar, radio button, switch,
pagination, the day/month/year pickers and the clock picker), so it is meant to
be combined with one of the other two. `rome` follows the Rome dashboard UI
kit: white surfaces on a light grey page, 1px borders, 8px radii, gradient
primaries and a 4px tinted focus ring. It is a complete skin: it covers every
component `bordered` and `filled` cover, and the ones the kit does not define
(accordion, notifications, snackbar, the clock, colour and range pickers) are
styled with the same vocabulary so nothing falls back to the bare component. Several design systems can be imported
at once and switched at runtime by toggling the class on `<body>`:

```scss
@use '@rolster/styles-foundations';
@use '@rolster/styles-foundations/components';
@use '@rolster/styles-foundations/design-system-bordered';
@use '@rolster/styles-foundations/design-system-filled';
```

```html
<body class="rls-design-system-filled">
  <div class="rls-app-body">...</div>
</body>
```

### Themes

`scss/foundations/colors.scss` (generated by `npm run colors:build` from one
base color per chromatic palette, see `AGENTS.md`) declares eighteen palettes — `standard`,
`primary`, `secondary`, `tertiary`, `success`, `info`, `warning`, `danger`,
`berry`, `ross`, `hope`, `mountains`, `amaizing`, `purple`, `amber`,
`smartness`, `obsidian` and `neutral` — each one as `--rls-<palette>-color-050` through
`--rls-<palette>-color-950`, plus the derived gradients (`100`, `300`, `400`,
`500`, `700`, `800`, `900`), backdrops (`400`, `900`), skeletons (`100` … `300`,
light and dark) and shadow. Borders are not part of a palette: a component
reads them from the active theme (`--rls-theme-border-*`) or from the neutral
app scale (`--rls-app-border-*`).

`scss/foundations/themes.scss` turns one of those palettes into the **active
theme**: the `--rls-theme-*` variables every component reads. It applies
`primary` on `body` by default and re-maps the active theme for any element
carrying `rls-theme="<palette>"`, so a subtree can use a different palette
without touching the components:

```html
<body app-theme="dark">
  <button class="rls-button" rls-theme="danger">Delete</button>
</body>
```

The light and dark variants are the same palette mapped in opposite
directions: `rolster-theme-light` uses the low tokens as backgrounds and the
high ones as text, `rolster-theme-dark` mirrors every pair (level 100 swaps
with 400 and 200 with 500, exactly as they do in light), so each level keeps
in dark the contrast ratio it has in light. A third variant, `dim`, is the
dark mapping with its base surface one step up (`color-900` instead of
`color-950`) over a lighter application chrome. The variants are applied under
`body[app-theme='dark']` and `body[app-theme='dim']`, so the theme switch of
an application is a single attribute with three values: `light` (or no
attribute), `dim` and `dark`.

`secondary` and `tertiary` are not picked by hand: the script derives them
from `primary` the way `setThemeScheme` does in `@rolster/react-components`,
`secondary` with the hue of `primary` at 40% of its chroma and `tertiary`
with that hue rotated 60 degrees at 70%, both from the `primary` seed.
Changing the seed of `primary` moves the three together, and
`SCHEME_VARIANT` in the script picks one of the six Material 3 variants
(`tonal-spot`, `vibrant`, `expressive`, `neutral`, `monochrome`, `fidelity`)
that `generateThemeScheme` also accepts.

Components carry a **default theme**, as Material does: the ones that act or
select stay on `primary`; `chip`, `accordion`, `alert`, `avatar`,
`message-icon`, `image-chooser` and `image-editor` read `secondary`; `badge`,
`poster`, `led`, `donut`, `notification` and `snackbar` read `tertiary`. The
default is written by `$rolster-theme-defaults` in `themes.scss` as
`:where(.rls-chip:not([rls-theme] *))`, with zero specificity and only
outside any themed subtree, so an `rls-theme` on the component or on an
ancestor still wins. `chip`, `badge`, `poster`, `led`, `accordion` and
`alert` paint with their theme without an attribute; `rls-theme="neutral"`
gives them back a grey look.

The neutral also comes as the **surface roles** of Material 3, on the same
slate hue: `--rls-surface` (the page, tone 98 in light and 6 in dark),
`--rls-surface-dim` and `-bright`, the five tiers
`--rls-surface-container-lowest`, `-low`, `-container`, `-high` and `-highest`
(100, 96, 94, 92 and 90 in light; 4, 10, 12, 17 and 22 in dark; dim lifts the
dark ones ten tones), the text roles `--rls-on-surface` and
`--rls-on-surface-variant`, the inverse pair `--rls-inverse-surface` and
`--rls-inverse-on-surface`, and `--rls-surface-tint`, the `main` of the body
theme. Each theme adds `--rls-theme-inverse-main`, its `main` for an inverse
surface. `colors:check` verifies `on-surface` at 4.5 on every tier. Elevation
is a tier plus a shadow level: `card`, sheets and the navbar sit on
`container-low` with `--rls-shadow-level-1`; `dropdown`, `popover` and the
suggestion lists on `container` with level 2; `modal`, `confirmation`,
`notification` and `snackbar` on `container-high` with level 3. The page, the
header and the toolbar read `surface`.

The four `fixed` roles follow Material 3's `primary-fixed` family: they are
declared in `rolster-theme`, not in the light, dark or dim mapping, so a piece
that must keep the brand color when the app turns dark, such as a brand badge
or a chip over a photo, reads `fixed` and `on-fixed` and stays the same in the
three modes. Avatar and poster read them by default in every skin (`fixed-dim`
and `on-fixed-variant` when contrasted); `colors:check` verifies both text roles
at 4.5 on `fixed` and `fixed-dim`.

Interaction follows the Material 3 **state layers**: `body` declares
`--rls-state-hover` (8%), `--rls-state-focus` and `--rls-state-pressed` (10%)
and `--rls-state-dragged` (16%), and every theme derives
`--rls-theme-main-hover` and `-main-pressed` as `on-main` at that opacity over
`main`, `--rls-theme-container-hover` and `-container-pressed` the same way
over `container`, and `--rls-theme-layer-hover`, `-layer-focus` and
`-layer-pressed` as `main` at that opacity over a transparent surface. The
neutral has `--rls-surface-layer-hover`, `-focus` and `-pressed` from
`on-surface`. A filled surface therefore lightens on hover in light and
darkens in dark, as in Material, instead of jumping a palette step.
`colors:check` keeps the text at 3 on the hover and pressed layers. Two more
state values follow Material: `--rls-state-disabled-content` (38%) and
`--rls-state-disabled-container` (12%) give `--rls-disabled-content`,
`--rls-disabled-container` and `--rls-disabled-outline` as `on-surface` at
that opacity; every disabled state paints with them instead of lowering the
opacity of the element, so a disabled control keeps its shape and reads the
same in the four skins. The color swatch of `led-color` is the one exception,
since dimming is the only way to disable a color. And `--rls-state-scrim` (32%) over `--rls-scrim-rgb` (black)
gives `--rls-scrim`, the neutral veil behind modals, sheets, the navbar drawer
and the floating lists; `--rls-theme-backdrop-400` and `-900` stay for a
themed veil. Keyboard
focus is `--rls-focus-ring`, a 3px solid outline in `--rls-theme-outline`,
with `--rls-focus-ring-offset` at 2px.

The active theme also exposes its colors as **roles**, named after what they
paint instead of their level. Each `on-*` role is the text of the surface it
names, and the same role changes step with `app-theme`:

| Role                           | Light | Dim   | Dark  | Use                                        |
| ------------------------------ | ----- | ----- | ----- | ------------------------------------------ |
| `--rls-theme-main`             | `600` | `300` | `300` | solid surface, themed text, icons          |
| `--rls-theme-main-hover`       | layer | layer | layer | `on-main` at 8% over `main`                |
| `--rls-theme-on-main`          | `050` | `950` | `950` | text on `main`                             |
| `--rls-theme-container`        | `100` | `800` | `800` | soft surface                               |
| `--rls-theme-container-hover`  | layer | layer | layer | `on-container` at 8% over `container`      |
| `--rls-theme-on-container`     | `800` | `100` | `100` | text on `container`                        |
| `--rls-theme-accent`           | `600` | `400` | `400` | fills without text: charts, bars           |
| `--rls-theme-outline`          | `600` | `400` | `400` | active border                              |
| `--rls-theme-outline-variant`  | `200` | `800` | `900` | decorative border                          |
| `--rls-theme-fixed`            | `100` | `100` | `100` | surface that keeps its color in every mode |
| `--rls-theme-fixed-dim`        | `200` | `200` | `200` | its stronger variant                       |
| `--rls-theme-on-fixed`         | `950` | `950` | `950` | text on `fixed`                            |
| `--rls-theme-on-fixed-variant` | `800` | `800` | `800` | secondary text on `fixed`                  |

`npm run colors:check` verifies that `on-container` reaches a contrast of
4.5 on its surface, `on-main` 3 on `main` (tone 50, meant for large text and
solid controls), hover included, and `main` and `accent` 3 on
`--rls-app-color-050`, for the eighteen palettes in the three modes.

Material 3 also defines two **contrast levels** above the standard scheme,
and `body[app-contrast='medium']` or `body[app-contrast='high']` applies
them on top of `app-theme`: the same roles move to stronger steps, in `body`,
in every `rls-theme` subtree and in the component defaults, while `on-main`
and the `fixed` family keep their step. The surfaces do not move either, but
their text does: `medium` lifts `on-surface-variant` to tone 20 (90 in dark
and dim) and `high` takes `on-surface` and `on-surface-variant` to 0 (100). `medium` keeps the 4.5
and 3 minimums with more margin; `high` asks 7 of the text roles and 4.5 of
the hover and pressed layers.

| Role                          | Medium light | Medium dark | High light | High dark |
| ----------------------------- | ------------ | ----------- | ---------- | --------- |
| `--rls-theme-main`            | `800`        | `200`       | `950`      | `100`     |
| `--rls-theme-container`       | `700`        | `400`       | `900`      | `300`     |
| `--rls-theme-on-container`    | `050`        | `950`       | `050`      | `950`     |
| `--rls-theme-accent`          | `700`        | `300`       | `800`      | `200`     |
| `--rls-theme-outline`         | `700`        | `300`       | `900`      | `100`     |
| `--rls-theme-outline-variant` | `600`        | `400`       | `800`      | `200`     |

The steps live in the `$rolster-contrast-roles` map of `themes.scss`, which
`rolster-theme-contrast` reads and `colors:check` validates per level. The
map also moves `--rls-theme-gradient-400`, the fill of the rome and gradient
skins, to the gradient of the level (`800` and `900` in light, `100` in dark).

The application chrome is separate from the theme: `--rls-app-color-050` …
`--rls-app-color-950` are a slate neutral on the Material 3 tones (`050` the
page, `100` and `200` soft surfaces and borders, `400` disabled text, `500`
secondary text with 4.5 on `050`, `600` body text, `900` titles), with dark
and dim scales of their own instead of a mirror of light. They follow `app-theme` on their own and each one falls back
to a `--rls-project-color-*` override, which is the supported way of rebranding
without forking the pack. The same override is read in every mode, so a value
meant for one of them must be declared under its `app-theme` selector:

```scss
@use '@rolster/styles-foundations';

body {
  --rls-project-color-900: #12263f;
  --rls-project-color-050: #fbfbfd;
}
```

To build a theme from your own colors, declare a palette with the
`rolster-theme` mixin of `foundations/helpers` and map it with the mixins of
`foundations/themes`:

```scss
@use '@rolster/styles-foundations';
@use '@rolster/styles-foundations/scss/foundations/helpers' as helpers;
@use '@rolster/styles-foundations/scss/foundations/themes' as themes;

body {
  @include helpers.rolster-theme(
    'brand',
    #0b2446,
    #103a6a,
    #0c4380,
    #094e9b,
    #0a63bf,
    #1780e0,
    #409cf0,
    #82bdf7,
    #bddbfa,
    #ddebfc,
    #f0f7fe
  );

  @include themes.rolster-theme('brand');
  @include themes.rolster-theme-light('brand');

  &[app-theme='dark'] {
    @include themes.rolster-theme-dark('brand');
  }

  &[app-theme='dim'] {
    @include themes.rolster-theme-dim('brand');
  }
}
```

### Mixins

**`scss/foundations/helpers.scss`** — palette declaration; the only foundations
partial that emits no CSS of its own.

| Signature                                                                                            | Description                                                                         |
| ---------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `rolster-theme($theme, $c950, $c900, $c800, $c700, $c600, $c500, $c400, $c300, $c200, $c100, $c050)` | declares the eleven color steps of a palette and its `--rls-<theme>-gradient-*`     |
| `rolster-theme-900($theme, $color)`                                                                  | sets `color-900` and derives `--rls-<theme>-backdrop-400` and `-900`                |
| `rolster-theme-700($theme, $color)`                                                                  | sets `color-700` and derives `--rls-<theme>-skeleton-100` … `-300` (light surfaces) |
| `rolster-theme-300($theme, $color)`                                                                  | sets `color-300` and derives `--rls-<theme>-skeleton-dark-100` … `-300` (dark)      |
| `rolster-theme-500($theme, $color)`                                                                  | sets `color-500` and derives `--rls-<theme>-shadow-color-500` and `-shadow-500`     |

**`scss/foundations/themes.scss`** — theme and border mapping.

| Signature                                      | Description                                                                                  |
| ---------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `rolster-theme($theme)`                        | maps a palette onto the active theme: colors, shadow, backdrops and borders                  |
| `rolster-theme-light($theme)`                  | maps the palette onto `--rls-theme-background/font-color/border/gradient/skeleton-*` (light) |
| `rolster-theme-dark($theme)`                   | the same pairs mirrored (100 ↔ 400, 200 ↔ 500), for dark mode                                |
| `rolster-theme-dim($theme)`                    | the dark mapping with `background-100`, `border-100` and `gradient-100` one step up, for dim |
| `rolster-app-border($width, $token)`           | builds `--rls-app-border-<width>-<token>` from `--rls-app-color-<token>`                     |
| `rolster-border-theme($theme, $width, $token)` | maps a palette border onto the active `--rls-theme-border-<width>-<token>`                   |

**`scss/foundations/flex-boxs.scss`**

| Signature           | Description                                                       |
| ------------------- | ----------------------------------------------------------------- |
| `flex_row($gap)`    | a row flexbox with `column-gap: $gap`; backs `.rls-flex-row-*`    |
| `flex_column($gap)` | a column flexbox with `row-gap: $gap`; backs `.rls-flex-column-*` |

**`scss/foundations/responsives.scss`**

| Signature           | Description                                                                            |
| ------------------- | -------------------------------------------------------------------------------------- |
| `responsive($size)` | emits the `.<size>-2-5` … `.<size>` width percentage classes for one breakpoint prefix |

It is applied as `rls-width-xs` (no query), `rls-width-sm` (≥ 361px),
`rls-width-md` (≥ 641px), `rls-width-lg` (≥ 961px) and `rls-width-xl`
(≥ 1241px).

**`scss/utilities/helpers.scss`** — spacing utilities.

| Signature                   | Description                                                             |
| --------------------------- | ----------------------------------------------------------------------- |
| `padding($size)`            | emits `.rls-pdg-{top,rgt,bot,lft,hrz,vrt}-<size>` and `.rls-pdg-<size>` |
| `padding-box-sizing($size)` | the same set as `.rls-pdx-*`, adding `box-sizing: border-box`           |
| `margin($size)`             | emits `.rls-mrg-{top,rgt,bot,lft,hrz,vrt}-<size>` and `.rls-mrg-<size>` |

All three are applied for the sizes `x4`, `x8`, `x12`, `x16`, `x24` and `x36`,
and read the value from the matching `--rls-sizing-<size>` token.

**`scss/utilities/layout.scss`** — responsive grid.

| Signature                | Description                                                                  |
| ------------------------ | ---------------------------------------------------------------------------- |
| `grid-base()`            | the shared grid container: `repeat(var(--rls-grid-columns), minmax(0, 1fr))` |
| `grid-responsive($size)` | emits the grid, column-count and span classes of one breakpoint prefix       |

It is applied for `xs` (no query), `sm` (≥ 420px), `md` (≥ 720px), `lg`
(≥ 1024px) and `xl` (≥ 1440px), producing `.rls-flex-<size>-grid-{8,12,16}`
(the container and its gap), `.rls-flex-<size>-grid-col-{12,8,6,4,2,1}` (the
column count) and `.rls-flex-<size>-col-1` … `-col-12` (the span of a child,
clamped to the column count of its container).

**`scss/foundations/typographics.scss`**

| Signature                  | Description                                                                      |
| -------------------------- | -------------------------------------------------------------------------------- |
| `typographic($name, $key)` | emits `.rls-<name>-font` and its weight variants from the `--rls-<key>-*` tokens |

It is applied to the eighteen scales `h1` … `h6`, `title`, `subtitle`, `body`,
`input`, `button`, `paragraph`, `label`, `span`, `smalltext`, `caption`,
`overline` and `tiny`. Each scale yields `.rls-<name>-font-default` (size,
letter spacing and line height), `.rls-<name>-font` (adding the default weight)
and the `-regular`, `-medium`, `-semibold`, `-bold`, `-extrabold` and `-black`
variants.

**`scss/components/organisms/data-table.scss`** — datatable cells; useful when
building a custom cell that must match the table.

| Signature                  | Description                                                                            |
| -------------------------- | -------------------------------------------------------------------------------------- |
| `datatable_cell_vars()`    | the `--rlc-*` overrides that shrink fields, posters and buttons to cell size           |
| `datatable_cell_control()` | layout of a control cell: centered, fixed width and reduced avatar, image and switch   |
| `datatable_cell_styles()`  | the `--truncated`, `--control` and `--actions` cell modifiers and their inner elements |

The column widths of a datatable are set with `.rls-datatable-col-2-5` …
`.rls-datatable-col-100`, which write `--rlc-datatable-col`, the flex basis of a
title, cell or data, and `.rls-datatable-col`, which grows into the remaining
width. They never use `!important`; a custom width is an inline
`--rlc-datatable-col` on the cell.

Below 640px a datatable inside an `.rls-datatable-stack` ancestor lays every
record out as a card: the head disappears, the cells wrap to their own line
with a `.rls-datatable-label` span shown as their caption, and the floating
cell becomes the footer. The `.rls-datatable-media`, `.rls-datatable-title`
and `.rls-datatable-toggle` cells form the first line, a
`.rls-datatable-tag` cell drops to the line below them at its own width, and
a `.rls-datatable-state` cell turns its checkbox into a chip that only shows
while checked. The `--rlc-datatable-stack-*` tokens tune the gaps, padding,
border, radius and colors of the card.

```scss
@use '@rolster/styles-foundations/scss/utilities/layout' as layout;

.dashboard__panel {
  --rls-grid-columns: 3;

  @include layout.grid-base();
}
```

A Sass module is evaluated once per build, so `@use`-ing a partial that also
emits CSS does not duplicate it when the pack is already imported.

### CSS custom properties

Every token is a CSS custom property, which is what makes the pack themeable at
runtime. Two prefixes coexist: `--rls-*` are the design tokens declared by this
package, and `--rlc-*` are the per-component overrides a consumer sets to tweak
one instance (for example `--rlc-icon-dimension` or
`--rlc-app-header-height`).

| Family       | Declared in                     | Tokens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------ | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Colors       | `foundations/colors.scss`       | `--rls-app-color-050…950` (overridable with `--rls-project-color-*`), `--rls-surface`, `-surface-dim`, `-surface-bright`, `-surface-container-{lowest,low,,high,highest}`, `-on-surface`, `-on-surface-variant`, `-inverse-surface`, `-inverse-on-surface`, `--rls-<theme>-color-050…950`, `-gradient-{100,300,400,500,700,800,900}`, `-backdrop-{400,900}`, `-skeleton-{100,200,300}`, `-skeleton-dark-{100,200,300}`, `-shadow-color-500`, `-shadow-500`                                                                                                                                               |
| Themes       | `foundations/themes.scss`       | the active `--rls-theme-color-050…900`, `-background-*`, `-font-color-*`, `-border-{100,300}`, `-border-1-500`, `-border-4-400`, `-gradient-{100,300,400}`, `-backdrop-{400,900}`, `-skeleton-{100,200,300}`, `-shadow-500`, and the roles `-main`, `-main-hover`, `-on-main`, `-container`, `-container-hover`, `-on-container`, `-accent`, `-outline`, `-outline-variant`, `-inverse-main`, `-main-pressed`, `-container-pressed`, `-layer-{hover,focus,pressed}`, `-fixed`, `-fixed-dim`, `-on-fixed`, `-on-fixed-variant`; `$rolster-contrast-roles` and `rolster-theme-contrast` for `app-contrast` |
| Borders      | `foundations/borders.scss`      | `--rls-app-border-1-transparent`, plus the `--rls-app-border-{1,2}-<token>` built by `rolster-app-border` (width 1 on `200`…`400`, width 2 on `100`, `200` and `500`)                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Sizings      | `foundations/sizings.scss`      | `--rls-sizing-x1`…`x8`, then `x10`, `x12`, `x14`, `x16`, `x18`, `x20`, `x22`, `x24`, `x26`, `x28`, `x32`, `x36`, `x40`, and the `--rls-border-1/2/4` widths                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Elevations   | `foundations/elevations.scss`   | the z-index ladder `--rls-elevation-backdrop` (1), `-raised` (2), `-floating` (4), `-navigation` (8), `-sticky` (16), `-dialog` (24), `-menu` (32) and `-notification` (48); the Material 3 shadow levels `--rls-shadow-level-0…5` (0, 1, 3, 6, 8 and 12 dp) built on `--rls-shadow-rgb`, `--rls-shadow-umbra` and `--rls-shadow-penumbra` (the slate grey of the old shadows at 0.24 and 0.12 in light, 0.4 and 0.2 in dark and dim); and `--rls-app-shadow-1`, `-2` and `--rls-app-shadow-center-{2,4,6,8}`, kept as aliases of levels 1 to 3                                                          |
| Typographics | `foundations/typographics.scss` | `--rls-font-weight-light…black` (300 to 900), `--rls-app-font-size` and its responsive ladder, plus `--rls-<scale>-font-size`, `-letter-spacing`, `-line-height` and `-font-weight` for the eighteen scales; the tracking comes from `--rls-letter-spacing-4…0` in `em`, negative on the headings (−0.01 to 0), +0.01 on body and titles and +0.025 on the small scales, following the Material 3 rule of opening the small text, with `.rls-letter-spacing-condense` and `-expanded` as alternative ladders                                                                                             |
| Animations   | `foundations/animations.scss`   | `--rls-standard-curve`, `--rls-deceleration-curve`, `--rls-acceleration-curve`, `--rls-sharp-curve`, `--rls-emphasized-deceleration-curve`, `--rls-emphasized-acceleration-curve` and `--rls-duration-{enter,exit}-{short,medium,long}` (zeroed under `prefers-reduced-motion`)                                                                                                                                                                                                                                                                                                                          |

The root entry adds the variables that bound the application shell, which the
`.rls-app-*` layout reads to size itself:

```css
:root {
  --rls-html-max-width: 100%;
  --rls-html-max-height: 100%;
}
```

Set them to a fixed value to embed the application in a region instead of the
whole viewport.

### Responsive font size

Every measure in the pack is expressed in `rem`, and `html` takes its font size
from `--rls-app-font-size`, whose default is `2px`. Scaling that single token
scales the whole interface — sizings, typography and component dimensions
alike.

The root entry already moves it with the viewport, so an application gets the
scale without importing anything else:

| Viewport | `--rls-app-font-size` |
| -------- | --------------------- |
| < 361px  | `2px`                 |
| ≥ 361px  | `2.125px`             |
| ≥ 376px  | `2.25px`              |
| ≥ 416px  | `2.5px`               |
| ≥ 641px  | `2px`                 |
| ≥ 1360px | `2.25px`              |
| ≥ 1820px | `2.5px`               |

On top of that, the `.rls-aspect-ratio` class grows the base size further on
wide screens. Below `1360px` it declares nothing, so the ladder above still
applies:

| Viewport | `--rls-app-font-size` |
| -------- | --------------------- |
| < 1360px | ladder above          |
| ≥ 1360px | `2.5px`               |
| ≥ 1820px | `2.925px`             |

The class goes on `<html>`, not on `<body>`: `--rls-app-font-size` is resolved
by the `html` rule itself, and a custom property declared on `<body>` is
visible to `<body>` and its descendants but never to its parent.

```html
<html class="rls-aspect-ratio">
  ...
</html>
```

### Assets

The package ships the font families below and an icon font, published under
`fonts/` and `icons/` and reachable through the `./fonts/*` and `./icons/*`
entries:

| Asset                          | Format                          | Declares                                       |
| ------------------------------ | ------------------------------- | ---------------------------------------------- |
| `fonts/dm-sans.scss`           | `.woff2`                        | `-rolster-dm-sans`, weights 100-900            |
| `fonts/google-sans.scss`       | `.woff2`                        | `-rolster-google-sans`, weights 100-900        |
| `fonts/kelson-sans.scss`       | `.woff2`                        | `-rolster-kelson-sans`, weights 100-900        |
| `fonts/mona-sans.scss`         | `.woff2`                        | `-rolster-mona-sans`, weights 100-900          |
| `fonts/plus-jakarta-sans.scss` | `.woff2`                        | `-rolster-plus-jakarta-sans`, weights 100-900  |
| `fonts/poppins.scss`           | `.woff2`                        | `-rolster-poppins`, weights 100-900            |
| `fonts/sora.scss`              | `.woff2`                        | `-rolster-sora`, weights 100-900               |
| `fonts/space-grotesk.scss`     | `.woff2`                        | `-rolster-space-grotesk`, weights 100-900      |
| `fonts/urbanist.scss`          | `.woff2`                        | `-rolster-urbanist`, weights 100-900           |
| `icons/rolster-icons.scss`     | `.woff`, `.ttf`, `.eot`, `.svg` | `-rolster-icons` and 248 `.rls-icon-*` classes |

The eighteen typographic scales live in `scss/foundations/typographics.scss`
and are the defaults for any typeface, including the system fallbacks.
Because `rem` is only 2px to 2.5px here, their `-line-height` tokens are sized
in real pixels rather than by ratio alone: at the smallest
`--rls-app-font-size` (2px) every scale keeps room above the accented
capitals and below the descenders of the tallest bundled faces, which is what
stops glyphs being clipped when a component sets `height` or `min-height` to
the line-height token. Tuned for the tallest faces, those defaults leave too
much air under the more compact ones, so each font stylesheet carries its
`@font-face` rules, points `--rls-app-font-family` at the family it declares
and redefines only the scale tokens that differ from the defaults for that
family (Poppins, the reference, redefines none). Each line height is the foundations line height scaled by the family's own
normal line height (ascender, descender and line gap, Poppins being the 1.5
reference the defaults were tuned for), never below the box that keeps the
accented capitals and descenders of its heaviest weight unclipped on both
macOS and Windows metrics, and never above the foundations default, rounded
up to the nearest 0.25rem (whole rem for the headings).

A family may also redefine `--rls-<scale>-font-size` when it reads small at
the sizes the defaults assume. Urbanist is the only one that does: it carries
the eighteen sizes at 110% of the defaults and recomputes its line heights
from those larger sizes under the same rules, so the face keeps its own
compact rhythm while rendering a tenth bigger.

Importing one after the root entry is what picks the typeface
of the application and its scale, so the order matters and only one
family should be imported:

```scss
@use '@rolster/styles-foundations';
@use '@rolster/styles-foundations/fonts/poppins';
@use '@rolster/styles-foundations/icons/rolster-icons';
```

The family name stays available for an explicit override, which is how a
second family is used for a single block:

```scss
.rls-display {
  font-family: -rolster-space-grotesk;
}
```

The `url()` of every `@font-face` is relative to the stylesheet that declares
it. A build that rebases relative urls resolves it inside `node_modules`;
plain `sass` resolves it against the output file instead, so there the binaries
have to be copied next to the generated CSS.

An icon is rendered by applying its class to an element; the icon stylesheet
resolves the glyph through a `::before` pseudo-element:

```html
<div class="rls-icon">
  <i class="rls-icon-activity"></i>
</div>
```

The `.rls-icon` wrapper comes from the components entry and sizes the glyph
through `--rlc-icon-dimension`; the `.rls-icon-*` class alone is enough when no
wrapper is needed.

### Consumers

`@rolster/react-components` and `@rolster/angular-components` are built against
this pack: their markup uses these class names and their appearance is driven
entirely by these tokens. Installing one of them means installing this package
as well, and the application is responsible for importing the root entry, the
components entry, at least one design system, a font and the icon font.

## Contributing

:sparkles: Daniel Andrés Castillo Pedroza
