# GitHub profile redesign — verification report

Date: 2026-12-09. Repository: `saadshr/saadshr`, local folder `github_readme`, branch `main`. Baseline: `faa7d6c`. No push or publication was performed.

## Outcome and design decisions

The profile now uses a navy engineering identity, separate desktop/mobile SVG banners, seven technology galleries with real brand marks, native Markdown navigation and three real application previews. Project descriptions were checked against source repositories and the unchanged PDF/LaTeX CV. The profile remains explicitly an engineering-student profile.

The original nine projects, 20 headings, 27 resolved link destinations and 53 image/widget references are retained. Historical badges, technology references and the original banner are accessible through a clearly labelled expandable archive. GitHub activity, trophies, profile views, followers, quote and contribution Snake remain visible in their original sections. The nine-project index replaces the overloaded overview table without removing its project information.

Palette: navy `#081526`, midnight `#10233F`, electric blue `#4F8EFF`, cyan `#22D3EE`, violet `#8B5CF6`, white `#F8FAFC`, secondary text `#A8B6C9`. SVG text uses system sans-serif fallbacks. Galleries use consistent logo capsules and text labels; algorithm names and concepts use text tiles rather than fabricated logos. Native text repeats the technology names for accessibility. No README JavaScript or stylesheet dependency was added.

## Verified content changes

- **MachineGuard AI:** replaced planned MLP/Streamlit status with three delivered TensorFlow/Keras MLP architectures, ML/DL comparison and a four-page Streamlit application. Preserved the author's data/ML contribution and distinguished the teammate's DL work. Random Forest detects 43/51 failures with 66 false alerts; selected MLP V1 detects 43/51 with 68 false alerts. Preserved synthetic-data and previously consulted test-set limitations; no industrial validation or remaining-useful-life claim.
- **SocketHub-C:** preserved C11/WinSock2, four native programs, TCP/passive FTP, file-access checks, automated checks and local unencrypted demonstration scope.
- **MetroPT-3 BI:** clarified ETL, Power Query, DAX, dimensional modeling, OLAP and three report pages; added report/presentation access and a real preview. Preserved 1,516,948 observations, 29,954 observations in four incident windows (1.97%). These are not individually confirmed failures or evidence of maintenance savings.
- **GLCM:** retained 944 unique DTD images, 72 features, six descriptors, SVM/Random Forest comparison, 53.50% test accuracy, 52.91% macro F1 and eight-page Streamlit application. Added real preview and presentation access. Retained historical-artifact and separate feature-selection experiment qualifications.
- **Gripper Vision AI:** retained Eurostyle Systems internship prototype, image segmentation, shape features and Random Forest gripper suggestion. No industrial performance was invented.
- **Customer segmentation:** retained K-Means 0.2903, Ward 0.2585, DBSCAN 0.2885 on 210 non-noise observations with 52.27% noise; PCA remains visualization-only.
- **Fraud detection:** added verified test population and precision/recall tradeoff: 76/95 detected frauds, 63 false positives, 80% recall, F1 0.6496 and ROC-AUC 0.9806. Disclosed selection/reporting on the same test set; SMOTE applies to training only.
- **Data Processing API:** preserved as a CV-described project, explicitly without a verified public repository.
- **SaadRent:** corrected stale React 18 to installed/locked React 19.2.5; verified React Router 7.14.2, Tailwind 3.4.19 and Laravel 11.51.0. Retained Bootstrap dependency, MySQL, JWT and customer/admin workflow descriptions.

The About section now reflects INDIA, ENSAM Rabat, industrial AI interests, the two-month summer-2026 internship and CV-listed languages. Technologies are distinguished as project use, academic/CV-listed exposure and ongoing learning. TensorFlow/Keras MLPs, scikit-image/GLCM, Seaborn, BI concepts and Tailwind receive appropriate visibility. Java/C++, MongoDB, Oracle PL/SQL, Angular, Docker and Cassandra are not presented as industrial expertise. CNN, PyTorch, PostgreSQL, Neo4j and IntelliJ were not confirmed and are not claimed.

## Evidence and files

Modified: `README.md`, `assets/profile-banner.svg`.

Added:

- `.gitattributes`: consistent SVG line endings and byte-preserved baseline/banner backups. Imported logo whitespace is normalized without changing vector geometry; download and normalized hashes are recorded separately when needed.
- `assets/profile-banner-mobile.svg` and byte-identical `assets/profile-banner.original.svg` backup.
- `assets/tech-logos/`: local brand SVGs, provenance hashes/URLs in `sources.json`, Devicon and Seaborn licenses. Devicon assets are pinned to v2.17.0; Seaborn comes from its official repository and Power BI from Wikimedia. Brand ownership remains with the respective owners. No fake scikit-image logo was substituted after its logo fetch failed.
- `assets/tech-panels/`: seven self-contained SVG galleries, without remote SVG dependencies.
- `assets/project-previews/`: optimized WebP derivatives of real MachineGuard, BI and GLCM screenshots. Original sources, hashes and dimensions are recorded in `project-images.json`; source screenshots were not modified.
- `scripts/profile_design.py`: reproducible SVG generation and local Markdown previews.
- `scripts/verify_profile.py`: preservation, resource, HTML/SVG and optional external-link checks.
- This folder: baseline README, protected-file hashes, source-repository audit, link/check results, local previews and requested before/after screenshots.

`project-audit.json` records the nine local repositories and inspected commits. Their public GitHub READMEs were also read; Gripper's public default branch is `master`, the others use `main`. Additional evidence included MachineGuard comparison CSV/final audit, package/composer lockfiles, evaluation reports and the profile's PDF/LaTeX CV. No CV, contribution SVG, Snake workflow or other repository was changed.

## Checks executed

1. `python -B scripts/profile_design.py --preview`: generated SVGs and before/after previews successfully. The baseline preview explicitly uses the original banner backup.
2. `python -B scripts/verify_profile.py`: **92 checks passed**, including original links/images/headings, local resource paths, balanced HTML, SVG parsing/safety and protected-file hashes.
3. `python -B scripts/verify_profile.py --links`: **77 external URLs checked; 76 returned HTTP 200**. LinkedIn returned HTTP 999, an automated-access restriction; manual verification remains necessary. Details: `links.json`.
4. Playwright local-preview checks at **1440, 768, 390 and 320 px**: no document-level horizontal overflow, seven galleries present, nine project headings present, local images decoded and native navigation targets resolved. The historical archive opens by mouse and keyboard Enter. With external images enabled, final desktop/mobile captures had no broken visible images, including activity widgets.
5. Direct visual inspection of banners, galleries, application previews, before/after captures and activity widgets. Desktop and mobile gallery/hero crops retained for closer review.
6. `git diff --check`: passed. Reviewed source changes and staged changes before local commits. No application build, model training or dependency installation was needed for this static Markdown/SVG change.

## Screenshots

Paths are relative to this report:

- [Before, desktop](before-1440.png) and [after, desktop](after-1440.png).
- [Before, mobile](before-390.png) and [after, mobile](after-390.png).
- [Desktop hero](after-hero-1440.png) and [mobile hero](after-hero-390.png).
- [Desktop technologies](after-skills-1440.png) and [mobile technologies](after-skills-390.png).

Serve the repository root with `python -m http.server 8020 --bind 127.0.0.1`, then open `http://127.0.0.1:8020/docs/profile-redesign/preview-after.html`. The preview stylesheet belongs only to this QA preview; the README itself does not rely on it. Screenshots are deliberate deliverables, not caches.

## Limitations

Browser checks use a local CommonMark/HTML preview with GitHub-like styles, not GitHub's server-side sanitizer or Camo image proxy. Final GitHub rendering can only be confirmed after an authorized publication. External widgets remain dependent on their providers and may change or rate-limit later. Expanded historical badges retain their original external dependencies.

The UI/UX reference wrapper could not access its configured frozen source folder and failed its integrity guard. Nothing was installed or bypassed; design decisions used the requested palette and available local skill principles. No scientific results were independently reproduced; metrics are attributed to the existing project artifacts. No full accessibility or performance certification is claimed.

Publication is intentionally pending explicit authorization. Local commits preserve reviewable history on `main`.
