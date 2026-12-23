# Atlas website

The Guided Reading website for Logbook Atlas: an overview, references for every active Atlas package, an example workflow, and a guide to the Logbook Atlas Core. The grouped skill directory stays available on every page; on mobile it opens from Browse skills.

## Edit and build

Run from this directory:

```sh
npm ci
npm run dev
```

The application uses React, TypeScript, Vite, and React Router. Edit skill summaries in `content.json`, the canonical stack in `../../stacks/atlas.json`, and the visual system in `src/styles/site.css`. Optional creative compositions set `optional: true` in `content.json`; their reference pages remain visible while the stack excludes them. Their source links use `creative-skills/`. The `/workflow/` walkthrough lives in `src/pages/Workflow.tsx`. Pages live in `src/pages/`; the persistent shell and internal navigation live in `src/components/`.

Each method in `content.json` has a `title`, `description` and `example`. Reference pages show the example beside the method it demonstrates. Write natural requests that distinguish the outcome and preserve its scope, rather than repeating invocation syntax in every example. Keep invocation instructions outside the example requests. The page establishes which skill is selected and explains any required choice, such as an undecided Atlas Figures treatment. A skill with one workflow gets one complete example; workflow steps are not presented as separate invocation modes. Named submethods, such as Interface Changes and Interface Audit or Run's Feature and QA-list choices, have separate examples. The complete skill remains the authority for behavior and limits. An optional `liveExample` shows a real result with a preview image and a link; its target must be public before the site is published.

Run `npm run typecheck`, `npm test`, and `npm run build` before publishing. `npm run preview` serves the production build on port 4173. The build emits a React entry at all catalog URLs, so direct reference links and refreshes work without depending on a host rewrite. Assets and fonts are bundled locally.

Sharing metadata uses the trusted production origin in `site.json`. The build writes canonical, Open Graph, and X card tags into every route’s initial HTML; client navigation updates the same fields. Overview and stack pages use `public/og.png`. Skill references use their own title and summary without inheriting the generic overview image. Run `npm run test:metadata` after building to check all generated HTML entries and the image dimensions. The fields follow the [Open Graph protocol](https://ogp.me/).

Internal links use client routing. Native view transitions hold the shell steady, reveal the next reading pane, and carry a selected skill name into its heading. Keyboard navigation and reduced-motion preferences use immediate navigation; browsers without native transitions retain client routing. Theme restoration runs in the document head before the first paint.

Tests run with Node's experimental global web storage disabled so jsdom owns the browser storage. This avoids Node 26's file-backed storage shadowing jsdom's localStorage.

The stack snapshot comes from the Atlas repository's `stacks/atlas.json`. `scripts/sync-stack.mjs` refreshes `stack.json`, `public/stack.json` and the legacy `public/assets/atlas-stack.json` before development or production builds. The build publishes `/stack.json` as the direct AFK import URL, while `/stack/` remains the human guide. An isolated publication checkout uses the saved snapshot. Root `pnpm check` rejects snapshot or catalog drift. The page recommends `afk install https://atlas.logbookfordevs.com/stack.json` or its `npx @logbookfordevs/afk install …` equivalent, supported since AFK 2.0.6. The app route is **Import pack in Kit → Packs (in AFK 2.0.7: Sources & Stacks)**. Installation saves a Logbook Atlas pack, which users turn on for Global to keep it always on. It does not promise direct manifest import into Core. Keep these instructions aligned with [AFK’s kit guide](https://github.com/logbookfordevs/ai-field-kit/blob/main/docs/kit.md#install-directly-from-a-manifest). Skill summaries are authored reference material; each page links to the complete skill and its source receipt.

Upstream credits are generated from the package source receipts into `upstream.json`. From the canonical `sites/atlas` directory, run `node scripts/sync-upstream.mjs ../..` after adopting or changing a source. In an isolated Sites checkout, pass the absolute Atlas repository path. The build consumes the saved snapshot; it does not need access to the parent repository. Original-reference links use the recorded commit and path. Explanatory origin text lives in `content.json`.

## Brand and assets

This surface uses Logbook's Walnut Day Chart palette and its paired Night Watch appearance, with Poppins, Literata, and IBM Plex Mono. Font licenses ship beside the stylesheet. Thelu is the approved micro toolbar master, converted to WebP without cropping, mirroring, or redesign; its origin is recorded in the adjacent JSON sidecar.

## Hosting

`.openai/hosting.json` binds this source to its existing Sites identity and declares `dist` as the static output. The publication checkout is isolated under the ignored `.sites-runtime/` directory. Use the Sites workflow to restore and publish this identity; do not register a replacement site.
