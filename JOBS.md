# Job board: one Codex chat does every job

KJ, 5 Dec 2026: "One cloud codex chat needs to do all jobs from now on."
This is the only entry point. KJ pastes one line into one Codex cloud chat:

> Open JOBS.md in this repo and do exactly what it says.

## START HERE (for the Codex chat)
1. Pull the latest `main`. Read this file again from the top.
2. Take the first job in the table below whose state is `PENDING` or `WORKING`. Change its state to `WORKING`, commit and push (`JOBS: start <job>`).
3. Open that job's file and do exactly what it says. Its rows, looks, references, save folder and commit rules all apply. Skip any row that already has a `DONE` line in that lane's `PROGRESS.md` or a picture in its folder: never draw a row twice.
4. Keep committing as the job file says (every three pictures). Before each push, pull `main` first so you never overwrite someone else's work.
5. Before you set a job DONE, pull `main` and re-read its job file: if rows were added while you worked, draw them too. When the job is finished, set its state to `DONE`, commit and push (`JOBS: done <job>`). Then go back to step 1 and take the next job. Do not stop to report or ask in between.
6. When no `PENDING` or `WORKING` job is left, add `ALL JOBS DONE <time UTC>` under Log, commit, push, and stop.

## If you have to stop (limit, error, chat ending)
Push everything already drawn, then add one line under Log: `STOPPED <time UTC> at <job> <last ID done>`. Commit and push. The next chat KJ opens reads this file and carries on from there, so nothing is lost.

## Rules for every job
- Drawing jobs: draw only with this chat's built-in image tool. No scripts, runners or code-made pictures, no paid services, API keys, downloads or installs. If this chat cannot make images, draw nothing and tell KJ in one sentence.
- Nothing private in this repo: no passwords, keys or personal details.
- Only Codex Implement adds or reorders jobs. You only change the State column and the Log.
- Picture bar (KJ, 10 Dec 2026: "Obito regressor is the sole series other than Harley Superman that we need to have 100% exact pictures all else can have some surprises it makes it more funny"). OR1 Obito Regressor and Harley Superman (HSV) jobs are EXACT: draw exactly what each row says (who, what, where, looks), nothing added or changed; rows that miss get redraw rows in the same job. Every other series (including RP2) is LOOSE: follow the row and the looks, but small surprises in the picture are fine.
- One job = one episode's whole picture collection (KJ, 10 Dec 2026: "We need to do the whole collection not packages"). Never stop part-way through a job to report; draw every row in it.

## Several chats at once (KJ may run more than one chat on the same job)
- Claim before you draw. Pull `main`, pick the next 12 rows (in the job's order) that have no picture file yet and no claim, and create one claim file `pictures/<folder>/CLAIMS/<first ID>_<last ID>.txt` with one line `<chat start time UTC> <first ID>-<last ID>`. Commit and push it at once (`CLAIM <first ID>-<last ID>`), before you draw anything.
- A row is taken if its picture file exists, or if any live claim file covers it. A claim is dead (its undrawn rows are free again) when the Log has a `STOPPED` line written after that claim, or when nothing has been pushed to the job's picture folder for 2 hours. Then claim the undrawn rows yourself in a new claim file; never edit or delete the dead one. Resume from any checkpoint the STOPPED line names.
- If your claim push is refused, pull with rebase. If another chat's claim now covers any of your rows, delete your own claim file (only yours), push, and claim the next free block.
- Before each row, pull `main` and skip it if its picture file now exists.
- Push every three pictures as the job file says. Always `git pull --rebase` before you push. On a conflict keep both sides: in `PROGRESS.md` keep every line from both chats; for any picture file that already exists on `main`, keep the one on `main` and drop yours. Never overwrite or delete another chat's file or claim.
- Row IDs, file names and the play order in the job's files never change.
- A part or job is finished only when every row in its list has its picture file on `main` (check after pulling), not just your own blocks. Leave unfinished rows to the chat that claimed them; if their claim has gone stale, claim and draw them.

## Jobs (in order)
| # | Job | File | Save folder | State |
|---|-----|------|-------------|-------|
| 1 | MN_P1 lane C (MP1-191 to MP1-289, 135 drawings) | `lanes/MN_P1/LANE_C.md` | `pictures/MN_P1/C/` | DONE |
| 2 | MN_P1 lane B, rows not yet drawn (up to MP1-190) | `lanes/MN_P1/LANE_B.md` | `pictures/MN_P1/B/` | DONE |
| 3 | MN_P1 fix MP1-398 (crest removed) | `lanes/MN_P1/FIX_MP1-398.md` | `pictures/MN_P1/E/` | DONE |
| 4 | MN_P1 fix MP1-395 (new line: hand closes on the ball) | `lanes/MN_P1/FIX_MP1-395.md` | `pictures/MN_P1/E/` | DONE |
| 5 | MN_P1 thumbnails, 3 versions (Sage Mode Minato, unhappy Kurama) | `lanes/MN_P1/THUMBS_MN_P1.md` | `pictures/MN_P1/THUMBS/` | DONE |
| 6 | MN_P1 thumbnails, 3 new designs (D1 rent collector, D2 face-off, D3 rising from the seal) | `lanes/MN_P1/THUMBS_D1-D3.md` | `pictures/MN_P1/THUMBS/` | DONE |
| 7 | MN_P1 thumbnail D3 redraw (one focal point: Sage Minato rising from the seal, angry Kurama) | `lanes/MN_P1/THUMBS_D3R.md` | `pictures/MN_P1/THUMBS/` | DONE |
| 8 | OR1 Obito Regressor E001 pictures (reference sheets first, then OR1-001 to OR1-260) | `lanes/OR1/LANE_OR1.md` | `pictures/OR1/` | DONE |
| 9 | OR1 Obito Regressor E001, the whole episode's remaining pictures in one go: 38 exact redraws first (`OR1_E001_EXACT_REDRAWS_v1.md` + `_v2.md` + `_v3.md`) + 2 story redraws + part 2 (197 rows OR1-001b...) + part 3 (843 rows OR1-001-n1...) = with job 8's 260, all 1,300 the episode needs | `lanes/OR1/LANE_OR1_PART2.md` | `pictures/OR1/` | DONE |
| 9b | OR1 Obito Regressor E001 exact redraws v4 (13 pictures: 11 barn-night views + OR1-029-n4 + OR1-003-n3), before job 10 | `lanes/OR1/LANE_OR1_EXACT_V4.md` | `pictures/OR1/` | DONE |
| 10 | RP2 Rimuru Uchiha Part 2 (Otsutsuki Uchiha Hybrid Part 2), the whole episode's pictures in one go: reference sheets first, then RP2-0001 to RP2-1786 (+191 cels on 83 KEY rows) | `lanes/RP2/LANE_RP2.md` | `pictures/RP2/` | WORKING |

Job 2 sits after lane C on purpose: an older chat was still drawing lane B on 5 Dec. By the time this chat reaches job 2, only rows that chat left undrawn remain, and step 3 skips the rest.

## Log
STOPPED 2026-12-05 17:09:41 UTC at MN_P1 lane C MP1-198 (this chat; MP1-197_r2 and MP1-198_r2 preserved). Another chat is actively completing lane C; ownership question is pending to prevent duplicate drawings. Lane B and MP1-398 fix are DONE and pushed.
ALL JOBS DONE 2026-12-05 20:01:48 UTC
ALL JOBS DONE 2026-12-06 06:13:58 UTC
ALL JOBS DONE 2026-12-06 08:45:50 UTC
ALL JOBS DONE 2026-12-06 09:07:42 UTC
STOPPED 2026-12-09 23:23:33 UTC at OR1 Obito Regressor E001 pictures OR1-069
STOPPED 2026-12-10 15:51:56 UTC at OR1 Obito Regressor E001 part 2 OR1-007b (this session only; another session published the overlapping images and advanced through this row).
STOPPED 2026-12-10 16:50:43 UTC at OR1 Obito Regressor E001 part 2 OR1-062b
STOPPED 2026-12-10 19:16:07 UTC at OR1 Obito Regressor E001 exact redraws v1 OR1-132_ex (reverse order, next OR1-099_ex; part 3 checkpoint OR1-216-n3).
PART 2 CHECKPOINT 2026-12-11 01:38:31 UTC at OR1-173b (next OR1-174b, within the OR1-170c to OR1-188b claim).
REFERENCE PASS 2026-12-11 14:20:25 UTC at RP2 Job 10: 66 sheets (38 LOOK, 28 PLACE) and receipts saved; KIYO_DAY/KIYO_NIGHT/KIYO_MEMORY excluded for user check. Reference-only scope complete; job remains WORKING; no storyboard rows started. Exact files: refs/RP2/REFERENCE_PASS_INDEX.md.
