# Obito Regressor E001 pictures (OR1), one lane

## START HERE: this is a drawing job
Draw with the image generation built into this Codex chat. Your first action is step 1 below, then the rows three at a time, without stopping to report or ask, until every row is drawn.
- No scripts, runners or code-made pictures (no Pillow, SVG, canvas or shapes). No paid image services, API keys, downloads or installs.
- If this chat cannot generate images, draw nothing, do not look for another way, and tell KJ in one sentence that picture making is not switched on in this chat.

KJ, 9 Dec 2026: "If the script is how the voice will be let's just make the cloud images for now". The script is KJ's approved v6.1a (with final-check wording fixes = v6.1b READ 918c369b). The voice reads it 1:1; real timings are set at assembly.

## The picture list
`lanes/OR1/OR1_E001_PICTURE_LIST_v1.md`: 260 rows (OR1-001 to OR1-260), 42 KEY. Its HOW TO DRAW, LOOKS, PLACES and story rules all apply. Read it in full first.
- Minato in this era wears a jonin vest and NO white coat (the white coat only as Hokage, late rows only).
- Never a black figure; the old man is a silhouette with white hair only; nobody hurts Rin; no text, letters, captions or watermarks in any picture.

## Step 1: reference sheets (do these first, once)
No reference pictures for this episode exist yet. `refs/OR1/STYLE__*.jpg` show the style only (clean anime TV look, Minato P1 era): match the drawing style, NOT those characters' outfits.
1. Draw one character sheet for each look code used in 3 or more rows: OBITO13, KAKASHI13, RIN13, MINATO, KAKKO, FUGAKU, ANBU, IWA_SQUAD, IWA_BIG, INTEL, THIRD, IWA_SCOUT. Front view and three-quarter view side by side, full body, plain light background, exactly as the LOOKS line says. Save as `refs/OR1/LOOK__<CODE>.jpg`.
2. Draw one place sheet for each place code used in 3 or more rows: CAVE, TG3, APARTMENT, RIVER_SHELF, ROOF_NOODLE, HOSPITAL, DEBRIEF_ROOM, POLICE_HQ, BARN, TEMPLE_POST, WAR_ROOM, SQUARE_BALCONY, MEMORY_DARK, MEMORIAL_STONE, FOREST_HOLLOW, NOODLE_SHOP, GORGE_BRIDGE, KONOHA_STREET, KAMUI, HILLSIDE_KUSA, CAVE_MOUTH. Wide establishing view, no people, exactly as the PLACES line says. Save as `refs/OR1/PLACE__<CODE>.jpg`.
3. Commit and push the sheets (`OR1 refs: sheets`). Rarer looks and places are drawn from their LOOKS/PLACES text in the row itself.
Skip any sheet that already exists.

## Step 2: the rows
- For every row, attach the matching LOOK__ and PLACE__ sheets to the image tool and keep faces, hair, clothes and places the same as the sheets every time.
- Save each picture as `pictures/OR1/<ID>.jpg` (example `OR1-001.jpg`), JPG quality about 90, 1920x1080 landscape. KEY rows also get `<ID>_k1.jpg` to `<ID>_k3.jpg` (1 to 3 cels: the same framing, the move in steps).
- Never overwrite a picture; a redraw is `<ID>_r2.jpg`.
- After each three rows, add one line per row to `pictures/OR1/PROGRESS.md` (`<ID> DONE <files>`), pull `main`, then commit and push (`OR1: <first ID>-<last ID>`).
- Lines starting `FIX` in PROGRESS.md are review notes: do those first, then carry on.
- Skip any row that already has a DONE line or a picture.
- When every row is done, add `OR1 FINISHED <count>` to PROGRESS.md, commit, push.
