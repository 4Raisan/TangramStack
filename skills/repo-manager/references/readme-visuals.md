# README visuals

## Banner and badges

Prefer original, editable SVG artwork for a requested README design. Preserve recognizable project branding. For a branded header, integrate the project name and tagline into the composition. Give informative images concise alt text and decorative images empty alt text where appropriate. Make the top action fit the project, such as Download, Try it, Quick start, Docs, or Paper.

### Choose the display size

- **Main README banner** — Center a 506 × 184 CSS px image with `width="506"` on the fallback `img` inside `picture`. Set the SVG’s intrinsic width and height to 506 and 184. Preserve a proportional viewBox such as `0 0 440 160` or use a 1012 × 368 raster export at 2×. Give the animated and static versions the same aspect ratio and bounds. Let the host shrink the image proportionally on phones. An explicit size request takes precedence.
- **Visible artwork** — Aim for about 435–440 px of visible artwork and a 110 px mark at rest. Measure the horizontal gap from the outermost visible logo edge to the first letter. Target about 24 px at rest and 11 px in the tilted pose. Sample intermediate frames as well, aiming for about 10 px at the closest approach on desktop. Scale these gaps with the banner on phones. Keep both text lines aligned. Reflow long text before reducing its size. Check the actual width in the rendered README, including phone widths around 300–360 px.
- **Pictures in the README body** — Choose dimensions for the detail in screenshots, diagrams and illustrations. Use available column width when it improves legibility. Apply this choice when the user asks to insert a picture inside the README. Reserve the compact banner dimensions for the project identity.

Use local relative paths for tracked assets. Build with a predictable font stack and editable text. Keep proportional geometry, a consistent intentional inset, and visible strokes. To trim a loose canvas, measure the composition bounds and include stroke extents, arrow markers, transformed content, and visible shadow/filter spread. Add the intended padding to those bounds to obtain the viewBox min-x, min-y, width, and height. Check first and last animation frames and intermediate extremes if content moves. For banners, leave the canvas transparent through the entire animation and in every fallback. Keep gradients, shadows and light effects confined to the foreground. Remove backplates, page-sized fills, grids and background glows. Choose exports that preserve alpha.

Use a few linked badges that serve the reader. Paper, website, docs, license, package version, releases and CI are useful when the destination and claim are real. Link to the actual paper, docs, license, package or workflow. Check badge scope, alt text, and wrapping. Keep a plain text route to essential links if images fail.

Use real workflow badges for CI. Link the badge to the matching workflow and check its path, branch, event filter, latest run and commit. Use a short descriptive label. Let the status drive the color, typically green for passing and red for failing. Keep pending, skipped, cancelled and unknown states distinct in text. Never paint a static badge green to imply passing CI. For custom labels, choose readable contrast on both themes and keep the state in words. Only show a workflow the project actually runs.

## 4Raisan portfolio preferences

Apply these preferences only to 4Raisan's portfolio. For other owners, follow their project's branding and instructions.

- Use [Cosplay](https://github.com/4Raisan/Cosplay/blob/master/docs/assets/cosplay-banner-motion.svg) as the artistic reference. Draw from the project's own motifs, for example tracing a real route with light, a restrained shimmer and pulsing nodes. Keep decorative light inside the artwork and preserve transparency.
- Use [OmniView](https://github.com/4Raisan/OmniView/blob/main/docs/assets/logo-motion.svg) for a quieter design with a crisp mark, compact two-line typography and a subtle highlight. Use [TangramStack](../assets/tangram-assembly.svg) for dimensional movement and independent text timing. Choose one direction suited to the product. Preserve the size and motion rules below unless the user specifies otherwise.

- Use Sparkle's green Actions badge as a reference when a project's existing workflow status answers a reader's question. A green badge from another repo is an example of style. Read the README and confirm the badge's purpose, workload, default branch, and current result before adding it. Center the badge when it belongs with an existing centered introduction.
- Check the visible introduction for repeated titles, taglines, and calls to action. Prefer one visible project identity, with meaningful alt text on an informative banner. Center a compact group when it works with that repo's typography and primary action. Keep long copy and instructions left-aligned. Use About for repository topics.
- Compare apparent artwork size, including icon, wordmark and visual padding, across the portfolio at desktop and mobile widths. Use a consistent display width within each composition type as a starting point. Adjust based on artwork bounds and form, preserving each brand. Trim dead space like CodeWeb's right margin, or balance deliberate space with restrained shapes like Quick Drop 11. Clip decorative elements to rounded card edges.
- For a new branded README or full redesign, use the animated banner workflow below. Retain an approved animated identity and improve it in place when it already serves the project.

## Animated banners

### Compose a single header

1. Use the project's own editable logo and colors. Confirm the exact spelling, capitalization and tagline against the existing README and assets. If a tagline is missing, derive a short factual line from the verified purpose when copywriting is in scope. Use the name alone alongside the mark if the wording is undecided.
2. Compose the mark, wordmark and tagline in one graphic. Make the name the clearest text, keep the tagline readable at phone width, and leave enough room for the moving mark at its widest extent. Reuse the existing hierarchy when a narrow or stacked layout works better. Keep the primary action below the artwork.
3. Give the image an accessible name using the project name and tagline. Use a single heading for the identity and avoid repeating the visible title or slogan underneath. Preserve existing heading links when replacing a text heading. Keep the purpose and essential actions readable with images disabled.

Use theme-aware foreground colors on transparent artwork. Set readable light-theme defaults, then switch text and accent fills with `@media (prefers-color-scheme: dark)`. Test the embedded result against the host page's actual color scheme. If its theme does not propagate, use separate transparent theme variants through `picture` and check each motion preference.

### Direct the motion

- Choose a visible transformation tied to the project. A stack can tilt to reveal layers, a recording mark can form a waveform, or a route can trace itself. Keep a geometric logo recognizable during the action. Preserve fitted pieces unless separation is part of the requested motion.
- Design the resting frame first. For a computer-generated look, give parts a consistent light direction, edge highlights, darker side faces and contact shadows. Tie the changing shadow, overlap or reflection to the part moving in depth. Keep flat marks recognizable and preserve approved silhouettes, colors and proportions at rest.
- Storyboard three poses. Start legible, move through a clear change of shape or position, then settle precisely into the original mark. Stagger related parts slightly and ease into place. Hold the layout dimensions fixed. For a README below a file listing, start with a short action and a longer hold in a seamless loop so a late reader sees it. Respect a requested one-shot reveal.
- Give the logo, title and tagline independent groups, keyframes and durations. Run them concurrently. Keep logo transforms and clipping local to the mark so even a spin or an unfolding layer cannot move, hide or cover either text line. Keep the text visible underneath any clipped highlight. Let the tagline accent successive phrases on its own cycle. Honor a request to animate only selected elements.
- The [working example](../assets/tangram-assembly.svg) tilts the complete mark every 6.4 seconds, sweeps light over the wordmark every 4.7 seconds and accents the tagline every 5.8 seconds. Rebuild the action from the target project's own artwork.

### Embed and verify

Use an editable, self-contained SVG with a complete static base. Keep motion inside `@media (prefers-reduced-motion: no-preference)`. Keep scripts, external fonts and remote assets out of the SVG. For animation requiring a render engine, keep the editable source and export settings, then export a lightweight animated image and a still. Check actual file sizes and loading before choosing an export.

Ship a separate still by default. Embedded SVGs can keep moving even when a browser requests reduced motion. Select the animated file with a positive motion query on the host page and put the still in the fallback image. Derive the still from the same resting frame, remove animation rules and regenerate it after design changes. See the [local browser preview](../assets/tangram-preview.html) and [static frame](../assets/tangram-static.svg). Adapt these repository-relative paths and alt text to the target.

```html
<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="assets/tangram-assembly.svg">
    <img src="assets/tangram-static.svg" width="506" alt="TangramStack — A small piece for complete systems.">
  </picture>
</h1>
```

1. Render through the intended `img` or `picture` element. Check desktop and phone widths in both themes. Capture with the page background disabled and check alpha at the outer edges and interior gaps. Inspect on light and dark surfaces for halos and text contrast. Compare the mark, name and tagline separately during the action, at rest and after a delayed scroll. Verify that logo and text effects overlap in time. At maximum logo movement both lines must remain readable and in their own bounds. Check for clipping, text collisions and loop jumps. A screenshot of one frame cannot establish motion.
2. Switch to reduced motion and confirm the loaded image and matching frames over the same interval. Check the static image with animation disabled. If a theme variant is necessary, account for both theme and motion preferences in source order.
3. After authorized publication, repeat on the rendered GitHub README. Inspect the selected image URL, allow for caching and confirm that it paints the intended revision. If the embed drops motion or ignores reduced motion, fix the source selection and retest. When safe playback is unavailable, use the still and link the animation separately. Report that limitation and distinguish local preview from live verification.

- Anime.js shows how to keep the README asset separate from the editable demo. Its compact theme-aware GIFs sit above a plain-text description, while the runnable example animates SVG paths with a JavaScript timeline. API Anything is a second reference for a wider SVG hero. Create original artwork from the target project's identity. [Anime.js README](https://github.com/juliangarnier/anime/blob/master/README.md) · [Anime.js source demo](https://github.com/juliangarnier/anime/tree/master/examples/animejs-v4-logo-animation) · [API Anything README](https://github.com/goodnight000/api-anything)

## Architecture SVGs and performance charts

For a full README design, prefer one editable, self-contained SVG for the main architecture. Match the complexity to the system. Start with a concrete operation and confirm each hop against the code. If a project already generates the diagram, update its source.

1. Choose a layout from the flow. [Cosplay](https://github.com/4Raisan/Cosplay/blob/master/docs/assets/architecture.svg) groups clients, gateway and destinations in columns. [Luxora](https://github.com/4Raisan/Luxora/blob/main/docs/assets/luxora-readme-architecture.svg) separates actors, services and deployment boundaries. [OmniView](https://github.com/4Raisan/OmniView/blob/main/docs/assets/architecture.svg) distinguishes the normal path from a specialized worker. [PyPack](https://github.com/4Raisan/PyPack/blob/main/assets/architecture.svg) shows a compact operation and its targets.
2. Place nodes on aligned rows and columns. Use consistent gutters, type sizes, strokes and corners. Anchor arrows at the middle of the correct edge, terminate at the destination border and reserve space for the arrowhead. Prefer short straight paths or right-angle bends with dedicated lanes. Reroute crossings, avoid running lines under text, and label ambiguous branches. Keep boundary outlines distinct from connectors.
3. Follow each path in the rendered image from source to destination. Check arrow direction, joins, markers, label clearance and clipping at normal README width and on a phone. Reorganize crowded groups before shrinking text. Provide meaningful alt text, an adjacent plain-language walkthrough and a full-size link when needed.

- Trace the actual components and flow using entrypoints, manifests, deployment config and the repository's current architecture documentation or graph. Give each diagram one job and label arrow direction, service boundaries and optional components where they affect understanding. Place a short text explanation next to it.
- Use a vendor's official logo from its brand kit or official repository when the project actually uses the technology and the terms permit the intended use. Record its origin and applicable attribution. Preserve proportions, colors and clear space as required. Pair each mark with a readable technology name, such as Neon. When the logo is unavailable, ambiguous or unsuitable, use a neutral icon and the name. Check the actual database or service before applying its brand.
- Use real benchmark data for charts. Show units, workload, hardware or runtime, comparison baseline and method. Link to reproducible measurements when available. Label scope and limitations. Keep benchmark plots, product screenshots and architecture diagrams distinct.

## Render before calling it done

1. Render in an image context (for example, an HTML img element), at normal README width and about 360 px. Open the result and inspect title hierarchy, type spacing and clipping, logo scale, arrowheads, overlaps, padding, and contrast on light and dark backgrounds. Test the exact relative paths and case.
2. For motion, follow [Embed and verify](#embed-and-verify). For static artwork, check the published embed when available and identify any unverified live behavior.

Study the composition, not the artwork itself: [MiroFish demo and screenshots](https://github.com/666ghj/MiroFish) · [Obscura navigation and platform downloads](https://github.com/h4ckf0r0day/obscura) · [turbovec badges and measured charts](https://github.com/RyanCodrai/turbovec) · [Harness² paper, website, docs and license badges](https://github.com/google-research/harness2) · [API Anything theme SVGs and motion](https://github.com/goodnight000/api-anything) · [OmniView wordmark and architecture](https://github.com/4Raisan/OmniView) · [GitHub image syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#images)
