# Obito Regressor E001 pictures: everything the episode still needs (OR1 parts 2 and 3)

EXACT SERIES (KJ 10 Dec): Obito Regressor pictures must be 100% exact. Draw exactly what each row says (who, what, where, looks), nothing added, swapped or invented. Rows that miss come back as redraw rows in this same job.

SEVERAL CHATS AT ONCE: follow the "Several chats at once" rules in JOBS.md (claim 12 rows in `pictures/OR1/CLAIMS/` before drawing, pull before each row, keep both sides on conflicts). `FINISHED` lines and DONE only when every row of that part has its file on `main`.

## START HERE: this is a drawing job
Draw with the image generation built into this Codex chat. Your first action is every EXACT redraw (section below: v1 29 rows, v2 6 rows, v3 3 rows), then the two STORY redraws, then the new rows three at a time, without stopping to report or ask, until every row is drawn.
- KJ wants Obito pictures 100% exact: before saving, check the picture against the row's who, where, look and action, and redraw it yourself if anything is off.
- No scripts, runners or code-made pictures (no Pillow, SVG, canvas or shapes). No paid image services, API keys, downloads or installs.
- If this chat cannot generate images, draw nothing, do not look for another way, and tell KJ in one sentence that picture making is not switched on in this chat.

## FIRST: exact redraws (KJ 10 Dec: "100% exact")
`lanes/OR1/OR1_E001_EXACT_REDRAWS_v1.md`: 29 rows already drawn that do not match their line (plus cels on the mask rows). Do these before anything else in this job. Read its HOW and looks (Kakashi's Sharingan and wound always his LEFT eye; Obito's war mask white with a ripple pattern and two eye holes, never the one-hole spiral mask).
- Redraw each from its row in `OR1_E001_PICTURE_LIST_v1.md` or `_PART2.md`, fixing exactly the named problem. Save as `pictures/OR1/<ID>_ex.jpg` (cels `<ID>_k1_ex.jpg` etc.). Never delete or overwrite the old file. Skip any row whose `_ex` file already exists.
- PROGRESS lines `<ID>_ex DONE <files>`; push every three (`OR1 exact: <first ID>-<last ID>`). When all are done add `OR1 EXACT v1 FINISHED <count>`, then go on to the story redraws and part 2.
- `lanes/OR1/OR1_E001_EXACT_REDRAWS_v2.md`: 6 more rows (part 3), same rules; finish with `OR1 EXACT v2 FINISHED <count>`.
- `lanes/OR1/OR1_E001_EXACT_REDRAWS_v3.md`: 3 rows, one daytime scene (training ground three). Draw them in BRIGHT DAY. Save OR1-211-n1 and OR1-211-n2 as `<ID>_ex.jpg`. OR1-211-n4 already has a wrong night `_ex`: do NOT overwrite or delete it; save the fix as `OR1-211-n4_ex2.jpg` (an `_ex2` file outranks `_ex` at assembly). Skip any of the three whose new file already exists. Finish with `OR1 EXACT v3 FINISHED <count>`.
- For exact redraws a row is taken when its `_ex` file exists or a claim covers `<ID>_ex`.
- More redraw lists may be added here later (v2, v3...): do any listed exact redraws before the next new rows.

## The list
This job finishes the whole episode in one go (KJ: "the whole collection not packages"). KJ, 10 Dec: "Let's get it closer to nawaki actually". This job now has TWO lists, done in order: part 2 (below), then part 3. With the 260 already in `pictures/OR1/` that is all 1,300 pictures the episode needs (plus the 2 redraws). Do every row of both lists before you set the job DONE.

`lanes/OR1/OR1_E001_PICTURE_LIST_PART2.md`: 2 STORY redraws first (OR1-170 + OR1-170_k1, OR1-156), then 197 new rows OR1-001b to OR1-256b (29 KEY). Read it in full first. Its HOW TO DRAW and story guard rails apply.
- Use the sheets in `refs/OR1/` (LOOK__, PLACE__) and the LOOKS and PLACES sections of `lanes/OR1/OR1_E001_PICTURE_LIST_v1.md`. Match the style of the part-1 pictures already in `pictures/OR1/`.
- Each new picture must show a different moment or angle from the part-1 picture with the same number (open it to check). KEY cels must each be a visibly new step of the move, never a near-copy of the main picture.

## Save
- `pictures/OR1/<ID>.jpg` (e.g. `OR1-001b.jpg`), JPG quality about 90, 1920x1080. KEY rows also get `<ID>_k1.jpg` to `_k3.jpg`.
- Redraws use the exact names the list gives (`OR1-170_r2.jpg`, `OR1-170_k1_r2.jpg`, `OR1-156_r2b.jpg`). Never overwrite any picture.
- After each three rows, add one line per row to `pictures/OR1/PROGRESS.md` (`<ID> DONE <files>`), pull `main`, commit and push (`OR1 part 2: <first ID>-<last ID>`).
- Skip any row that already has a DONE line or a picture.
- When every part-2 row is done, add `OR1 PART2 FINISHED <count>` to PROGRESS.md, commit, push, and go straight on to part 3. Do NOT set the job DONE yet.

## Part 3 (after part 2, same job)
`lanes/OR1/OR1_E001_PICTURE_LIST_PART3.md`: 843 rows OR1-<nnn>-n<k> (e.g. OR1-001-n1), no KEY cels. Read its HOW TO DRAW in full: one picture per voice sentence or clause, keep the place, people, light and clothes of the "After" picture, and every picture clearly different from the one before it (never a near-copy).
- Save as `pictures/OR1/<ID>.jpg`, JPG about 90, 1920x1080. Skip any row whose file already exists.
- Same PROGRESS lines and push every three rows (`OR1 part 3: <first ID>-<last ID>`).
- When every part-3 row is done, add `OR1 PART3 FINISHED <count>` to PROGRESS.md, commit, push, then set job 9 DONE.
- `lanes/OR1/OR1_E001_FULL_ORDER.tsv` is the play order for assembly (not a drawing list).
