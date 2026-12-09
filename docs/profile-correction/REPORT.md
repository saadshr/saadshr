# GitHub profile correction — delivery report

Date: 9 December 2026. Repository: `saadshr/saadshr`. Branch: existing `main`; starting commit `de8ef67`. The user subsequently authorized local commits and publication on `main`.

## Result

The current README was refined in place. It now uses light blue SVG assets, a contact bar with recognizable icons, a four-column project table, nine matching detailed project descriptions, resource links with icons, compact project technology logos, eight light technology categories, an expanded DataCamp course card, light activity widgets and separate CV view/download buttons.

The previous instruction to preserve every visual has been superseded by this mission. Data Processing API, the badge archive, repeated technology badges and all seven obsolete dark technology panels were removed. Application screenshots are no longer embedded in project descriptions. Their original files and the three existing WebP previews were preserved.

## Skills audit

Installed **`create-readme`**, from [GitHub's awesome-copilot catalogue](https://github.com/github/awesome-copilot/tree/main/skills/create-readme). Its instructions were read before installation; the observed source HEAD was `a79765242d31b158ce279f11a88f7eb155a52aea`. It supplies concise GFM structure, repository inspection and readable technical writing. The skill contains instructions rather than executable helpers. Its recommended README examples were consulted. It becomes automatically discoverable on the next turn and was read directly for this task.

Reused **skill-installer**, **frontend-design-intelligence** and the available **PDF** guidance. The UI/UX skill supplied hierarchy, responsive, contrast and quality checks. Its external reference wrapper could not access the pinned source folder and failed closed; no bypass or source update was attempted.

Reviewed but did not install documentation-writer, readme-blueprint-generator or doc-coauthoring: their document-type/approval workflows or project scaffolding added no useful capability to this fully specified profile task. No suitable dedicated profile-design, GFM-validation or SVG-optimization skill with a clear additional benefit was found in the reviewed official OpenAI/GitHub sources. These needs were handled using the [GFM specification](https://github.github.com/gfm/), primary provider documentation, SVG code and browser checks. No invented skill, duplicate frontend framework or dependency was installed. This is a static Markdown/SVG correction, not a new frontend application; frontend-app-builder's app-concept workflow was not applied.

Machine-readable details: [skills.json](skills.json).

## Portfolio as source of truth

Both the deployed [portfolio](https://saadshr.github.io/) and its local `index.html` contain the same nine projects:

1. Smart Industrial Maintenance BI.
2. SocketHub-C.
3. GLCM Texture Classification.
4. Gripper Vision AI.
5. Customer Segmentation.
6. Smart Fraud Detection.
7. MachineGuard AI.
8. SaadRent.
9. Interactive Portfolio.

This replaces the previous nine-item selection by removing Data Processing API and adding the actual portfolio project. The source commit, index hash and existing portfolio resources are recorded in [portfolio-source.json](portfolio-source.json). Table and detail entries share the metadata in [projects.json](projects.json).

The CV PDF was read without modification. The project READMEs, dependency files and existing evaluation evidence were consulted. Eight non-portfolio projects span nine repositories because SaadRent has separate frontend/backend repositories. The portfolio source was inspected separately. Current revisions are in [repository-audit.json](repository-audit.json). MachineGuard and Fraud had advanced since the previous audit: their changes concern a local engineering report and dashboard visuals; the application evaluation figures remain unchanged.

Descriptions preserve verified MachineGuard RF/MLP results, synthetic-data/test-use limitations, BI incident-window interpretation, GLCM metrics, segmentation noise coverage, Fraud model-selection limitation and SaadRent lockfile versions. Contribution ownership remains explicit. No new industrial performance is claimed. MachineGuard's engineering report is now published: its PDF URL returned HTTP 200 after the user confirmed publication. It is linked in the table and detailed resource row, and mentioned in the project description. No live ML application demo or presentation was invented.

## Visual and content changes

- **Identity and contacts:** desktop/mobile light banners; five reusable SVG navigation buttons for resume, portfolio, GitHub, LinkedIn and email. GitHub and LinkedIn use real Devicon brand geometry; document/globe/envelope symbols are consistent blue line icons. Native internal navigation remains text-accessible.
- **Projects:** compact table with Project, Description, Technologies and Resources; detailed English paragraphs; resource icons immediately below each paragraph, followed by 28 px technology logos and readable technology names. Concepts without a verified local logo remain plain labels.
- **Tech Stack:** eight discipline categories, 420 × 178 SVG cards, two across on desktop and wrapping naturally on mobile. Real brand marks have no oversized white frames. Academic/CV-listed exposure and continuing learning remain distinguished in native text. No CNN/PyTorch expertise was added.
- **DataCamp:** a light desktop/mobile course card, completion date 14 November 2026, four-hour duration, real provider mark, Python/scikit-learn logos, official syllabus and the existing portfolio certificate PDF. The [official course](https://www.datacamp.com/courses/supervised-learning-with-scikit-learn) confirms Python, four hours, classification/regression, evaluation, tuning and preprocessing/pipelines. Completion date comes from the user's statement and existing portfolio evidence. It is labelled a statement of accomplishment rather than a larger professional credential.
- **Widgets:** summary/languages use the documented `github` theme; streak uses documented light/custom color options; trophies use the documented `flat` theme; quote uses `light`. The existing light Snake animation and daily workflow are preserved.
- **CV:** `VIEW MY CV` links to GitHub's PDF file viewer; `DOWNLOAD MY CV` links to the raw file. Buttons sit beside each other on desktop and wrap on mobile. The original professional resume description is unchanged.

Primary widget references: [summary cards](https://github.com/vn7n24fzkq/github-profile-summary-cards), [streak options](https://github.com/DenverCoder1/github-readme-streak-stats), [trophy themes](https://github.com/ryo-ma/github-profile-trophy#apply-theme), [quote themes](https://github.com/PiyushSuthar/github-readme-quotes#themes).

## Files

Modified: `README.md`, both current `assets/profile-banner*.svg` files, `assets/tech-logos/powerbi.svg`, logo provenance `sources.json`, `scripts/profile_design.py` and `scripts/verify_profile.py`.

Added assets:

- `assets/buttons/`: five contact buttons and two CV buttons.
- `assets/icons/`: ten reusable brand/resource icons.
- `assets/tech-stack/`: eight light category SVGs.
- `assets/certifications/`: desktop/mobile course cards.
- Three local logos: LinkedIn and PowerShell from pinned Devicon v2.17.0; DataCamp from Simple Icons v15.0.0. Sources and hashes are recorded in `assets/tech-logos/sources.json`; existing licenses remain. A duplicate, unreferenced Power BI SVG ID was renamed without changing logo geometry.

Removed: seven generated files under `assets/tech-panels/`. Their historical versions remain in Git history. Earlier audit screenshots remain historical evidence, not the current preview.

This report folder contains the before README, selected project/source metadata, protected hashes, link/contrast/check results, preview and requested screenshots. No CV, Snake source/workflow or other repository was modified. No global configuration was changed; the explicitly requested skill installation is the only addition outside this repository.

## Verification

- `python -B scripts/profile_design.py --preview`: generated current README, SVG assets and local preview.
- `python -B scripts/verify_profile.py`: **203 checks passed**. Includes exact portfolio repository selection, nine table/detail entries, removed project/badges/screenshots, light widget parameters, all local paths, valid HTML nesting, accessible image attributes, displayed SVG parsing/safety/unique IDs and protected hashes.
- External checks: **40 URLs, 39 HTTP 200; LinkedIn HTTP 999** (automated access refused). Existing report/presentation links, widget URLs and the certificate PDF responded. Full results: [links.json](links.json).
- Browser checks at **1440, 768, 390 and 320 CSS px**: no page-level overflow, no broken visible images, all eight categories present. The project table scrolls horizontally at mobile widths; it stays within the page.
- All five internal navigation targets resolve. Clicking Selected Work remains in the local preview after correcting its preview-only base-URL issue. Native links are keyboard focusable.
- Opened the CV viewer URL in a browser and confirmed GitHub's PDF file page. Clicked the download button: browser download completed as **`saad_sahraoui_cv.pdf`**, without failure. The test download was deleted afterward.
- Visually inspected all seven requested desktop sections and mobile hero, technology, certificate and CV views. Main SVG text/background pairs range from **4.85:1 to 13.80:1**; CV button text ratios are **5.17:1 and 8.72:1**. These measurements do not certify all third-party widget/brand colors or full WCAG compliance.
- `git diff --check`: passed. No model training, dependency installation or application build was needed.

## Screenshots and preview

Desktop: [hero/navigation](hero-desktop.png), [project table](projects-desktop.png), [project description](project-detail-desktop.png), [technology gallery](tech-stack-desktop.png), [certification](certification-desktop.png), [activity and trophies](activity-desktop.png), [resume buttons](resume-desktop.png).

Mobile: [hero](hero-mobile.png), [technologies](tech-stack-mobile.png), [certification](certification-mobile.png), [resume/quote/Snake](resume-mobile.png).

Serve the repository root with `python -m http.server 8020 --bind 127.0.0.1` and open `http://127.0.0.1:8020/docs/profile-correction/preview.html`.

## Remaining limits

The preview uses local CommonMark/table rendering and GitHub-like CSS; the README itself has no CSS/JavaScript dependency. GitHub applies its own additional sanitization and native light/dark page styles. The new SVGs remain light in either host theme, but a README cannot force GitHub's whole page background. Actual rendering through GitHub's sanitizer/Camo awaits an authorized publication.

LinkedIn requires manual verification. External widgets depend on their providers and can rate-limit or change. Screen-reader, Safari/Firefox and full accessibility audits were not performed. Previously generated application screenshots were intentionally retained. The user authorized committing and pushing this correction on `main` after review.

## Follow-up — gallery alignment and Kaggle

The gallery now uses four self-contained SVG pairs, each with two parallel cards, filling the README width without relying on GitHub's inline-image wrapping. Mobile sources stack each pair for readable labels. Entries without local brand logos were removed from the cards; project descriptions retain the methods and concepts. Kaggle was added to the hero and contact navigation using its Devicon v2.17.0 logo and the user-provided profile URL (HTTP 200).

Verification: 212 checks passed. Isolated Chrome rendering at 1440 and 390 px confirmed four full-width pair images, correct desktop/mobile source selection, no page overflow and both Kaggle links. The shared Playwright browser was busy and the in-app browser unavailable, so the installed local Playwright library drove an isolated headless Chrome session; no browser or dependency was installed. Temporary review screenshots were removed after inspection.

## Follow-up — certificate thumbnail

The certification card now embeds the existing portfolio certificate mockup on the right, with a stacked mobile layout. The complete card retains its existing PDF destination. The 1040 × 680 PNG is reused byte-for-byte (887 × 511 certificate source), without artificial upscaling or a native-4K claim; its provenance is recorded in `assets/certifications/datacamp-preview.json`. It is embedded as PNG data in each self-contained SVG, avoiding external image dependencies. All 212 checks passed, and both SVG image-mode renderings were inspected in isolated Chrome. This addition is committed locally; publication was not requested in this follow-up.
