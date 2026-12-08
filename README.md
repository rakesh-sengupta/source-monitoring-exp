# Source-monitoring experiment (cue availability at encoding)

jsPsych 7.3 experiment, the follow-up to the pilot on source memory for AI-generated text.
Participants read sentences in three blocks (marked / unmarked-informed / co-produced), then answer
recognition, source, confidence and belief questions; a second session retests after 48 h.

```
index.html                     the experiment
stimuli.js                     sentence sets A/B/C, foils, content questions (built from stimuli/build/items.py)
stimuli/GENERATION_LOG.md      where the human and AI sentences came from; norming rule
stimuli/norming_sheet.csv      blind rating sheet for norming (57 sentences)
stimuli/norming_key.csv        key for the rating sheet (do not give to raters)
stimuli/build/                 items.py (all sentences) and build.py (writes stimuli.js + norming files)
gdrive/Code.gs                 Google Apps Script that saves each CSV into a Drive folder
analysis/analyze_source_monitoring.py   analysis of the downloaded CSVs
.github/workflows/pages.yml    publishes the site to GitHub Pages
.nojekyll                      tells Pages not to run Jekyll
```

## Design

| | |
|---|---|
| Study items | 30: 3 sets x 10 (5 human, 5 AI). Each set is studied in one block; the set-to-block mapping rotates across participants. |
| Human sentences | Manvi Yadav's, verbatim (19 of her 20; see `stimuli/GENERATION_LOG.md`) |
| AI sentences | Generated and matched to the human sets on topic mix and length |
| Foils | 4 per session (2 human + 2 AI); different foils in session 2 |
| Session 1 test | 30 studied + 4 foils, four questions each |
| Session 2 test (48 h) | 18 studied (3 per block x source) + 4 new foils |
| Filler | 12 content questions, 2 per set x source |
| Duration | about 40 min (session 1), about 10 min (session 2) |

The design scales with `stimuli.js`. To reach the originally planned 10 human + 10 AI per block,
add 5 more human sentences per set (plus 3 more human foils per session) to
`stimuli/build/items.py`, add matched AI sentences, and rebuild. Nothing in `index.html` changes.

### Co-produced block
- **AI items:** the participant clicks *Generate*. Two drafts of the same fact type out one after
  the other, in random order, and the participant keeps one. The kept draft is the one shown at test.
- **Human items:** the participant clicks *Retrieve*. One sentence types out and they keep it.
- Both kinds appear in the same box at the same typing speed, so the only difference is what the
  participant does, not how the text looks.
- The drafts are pre-written (`text` and `alt` in `stimuli.js`); the debrief says so.

## Links for participants

```
https://<owner>.github.io/<repo>/?pid=001              session 1
https://<owner>.github.io/<repo>/?pid=001&session=2&ch=12112    48-h follow-up
```

**Session 2 must use the link shown at the end of session 1.** Its `ch=` part records which
drafts the participant kept in the co-produced block, so session 2 shows the same versions. The
link is also saved in every row of the session-1 data (column `s2_link`), so you can copy it from
the CSV when you email participants. If `ch=` is missing, session 2 falls back to what the same
browser stored. If that is also missing, it shows the first draft and marks those rows
`draft = unknown`.

Use numeric, sequential PIDs (001, 002, ...). PIDs 001-018 cover all 18 combinations of block
order (6) x sentence-set rotation (3), so N = 54 or 72 balances exactly. To set them by hand
instead, add `&order=0..5&rot=0..2`.

## Before collecting real data
1. Fact-check the AI sentences, then norm all sentences with `stimuli/norming_sheet.csv`. The
   rule is in `stimuli/GENERATION_LOG.md`.
2. Replace `[INSERT IRB-APPROVED CONSENT TEXT BEFORE RUNNING.]` in `index.html`.
3. Run 2-3 lab members through both sessions and check their files with the analysis script.

## Setting up GitHub Pages (once)

1. The repository must be **public** (Pages on a private repo needs a paid plan).
2. **Settings -> Pages -> Build and deployment -> Source: "GitHub Actions"**.
   (Not "Deploy from a branch".)
3. **Settings -> Actions -> General**: "Allow all actions and reusable workflows" is selected.
4. Push to `main`, or go to **Actions -> "Deploy experiment to GitHub Pages" -> Run workflow**.
   When the run is green, the site URL appears in the run summary and under Settings -> Pages.

### If the deployment still does not run

| Symptom | Cause / fix |
|---|---|
| No workflow appears in the Actions tab | The `.github` folder was not uploaded. Drag-and-drop in the GitHub web page skips hidden folders (names starting with a dot). Either push with git / GitHub Desktop, or in GitHub click **Add file -> Create new file**, type the name `.github/workflows/pages.yml` and paste the file's contents. Do the same for `.nojekyll` (an empty file). |
| Workflow exists but never starts | The default branch is not called `main` (check the branch dropdown). Rename it to `main`, or change `branches: [main]` in `pages.yml`. Also check that Actions are enabled (step 3). |
| Run fails at "deploy" with "Branch not allowed to deploy" | **Settings -> Environments -> github-pages -> Deployment branches**: allow `main`. |
| Run fails at "configure-pages" / "Get Pages site failed" | Pages is not enabled or the Source is not "GitHub Actions" (step 2). |
| Site loads but is blank | Open the browser console (F12). Usually `stimuli.js` is missing or has a syntax error. Rebuild it with `stimuli/build/build.py` rather than editing it by hand. |
| Old version still showing | Hard-reload (Ctrl+Shift+R); Pages can take 1-2 minutes after a green run. |

## Analysis

Put all the CSVs in one folder and run:

```
python analysis/analyze_source_monitoring.py <data_folder>
```

It prints:
- data-quality checks;
- item and source memory by condition;
- source-memory SDT (signal detection);
- confidence-accuracy;
- belief by attributed source;
- item-level screening tables.

It also writes `tidy_test_items.csv`, which includes the kept draft for co-produced AI items.
Needs pandas, numpy and scipy.
