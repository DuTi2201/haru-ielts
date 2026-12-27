# Haru English (IELTS Academic 6.5) — handoff notes

Read this first. It says what exists, what is checked, what is not, and what to do next.
Update it in the same commit as any work you push.

## Goal
A private self-study app for one Vietnamese learner: from a weak base (about band 3.5–4.0) to
IELTS Academic 6.5. Study time 2–4 hours a day. Exam window: September 2027 to January 2028.
Design target: Listening 7.0, Reading 7.0, Writing 6.0, Speaking 6.0.
Gate before booking the test: three Cambridge tests in a row, timed, on a computer, with
Listening ≥ 30/40, Reading ≥ 30/40, Writing and Speaking ≥ 6.0 on a calibrated marker.

## Repositories
| Repo | What | State |
| --- | --- | --- |
| `DuTi2201/haru-ielts` | backend, fork of `haru-korea` at `e93bc78` | B1 course live; schema renamed to English (`headword`, `*_en`, `exam_tip_vi`); deployed on `haru-vm` |
| `DuTi2201/haru-ielts-journey` | frontend, fork of `haru-korean-journey` at `e8dcb2f` | adapted to IELTS/English, renamed fields, deployed at `https://ielts.34-9-216-231.sslip.io` |
| `DuTi2201/haru-korea`, `haru-korean-journey` | the Korean product, live | do not change from this project |

## Decisions the owner has made
* Host: upgrade the existing Haru VM (2 vCPU, 2 GB RAM, already swapping) to 4 GB (`e2-medium`, done 2026-11-10 after full DB backup) and run a second
  api + worker + db + redis stack (`haru-ielts`) with its own database (`haru_ielts`).
* Hostname & Frontend: `https://ielts.34-9-216-231.sslip.io` (verified `34.9.216.231` is a reserved external static IP `haru-ip`), served by Caddy (static build of `haru-ielts-journey` + reverse proxy `/api/*` and `/healthz` to `haru-ielts-api-1`).
* Credentials & Backups: reuse Gemini / Google TTS / Azure Speech / GCS credentials from the VM's `.env.prod` (never committed), with a separate `JWT_SECRET`, separate `POSTGRES_PASSWORD`, and separate GCS backup prefix (`backup-ielts/`).
* Single-user access: owner account uses the same admin email as Haru Korean; registration (`/api/v1/auth/signup`) is closed once the owner account exists; billing and paywalls are disabled.
* Writing length: count words (IELTS standard, `30–90` words in `writing_task` of `scripts/b1/build.py` for B1 unit writing tasks) instead of Korean characters.
* Keep service modules: only detach Korean routers from `app/api/router.py` and remove Korean seed files/folders; keep the service modules in `app/services/` (`editorial`, `daily`, `real_exam`, `onboarding`, `conversation`, `presentation`, `debate`, etc.).
* Four-skills course books: use both Mindset for IELTS and Complete IELTS Bands 5–6.5.
* Deploy all of Destination B1 at once, with listening, speaking, reading and writing tied to each unit.

## Deployment & Adaptation Plan (2026-11-10)
1. **Item 1 — Boot with the B1 seed (`feature/b1-boot`)**:
   - Remove Korean seed folders (`nikl`, `exams`, `passages`, `editorial`, `placement`, `images.json`, `practice_support.json`, `practice_tiers.json`, `practice_type_tips.json`, `word_icons.json`).
   - Switch off Korean-only routers (`topik_bank`, `editorial`, `daily`, `chats`, `real_exam`, `billing`, `admin_abuse`, `onboarding`, `audio.corpus_router`, `writing`, `conversation`, `conversation_history`, `presentation`, `debate`) and Korean-only beat tasks (`reconcile-billing-orders`, `discover-editorial-candidates`).
   - Adapt `lesson_seed.py`, `roadmap.py`, `journey.py`, and `essay_check.py` (word count instead of character count; B1 lesson writing limits set to `30–90` words in `scripts/b1/build.py` and regenerated).
2. **Item 2 — Migrations**:
   - Add `e8f1a3c5d7b9_english_ielts_seed_cleanup.py` on top of `b7d2f9a4c1e6` that removes seeded Korean rows (`editorial_source`, Korean `product_setting`, TOPIK `question_type`) and seeds IELTS `question_type` rows without modifying historical migrations.
3. **Item 3 — Voices**:
   - Update `azure_tts.py` to accept `en-GB-*Neural` and `en-US-*Neural` voices (default `en-GB-SoniaNeural` / `en-GB-RyanNeural`), bypass `korean_g2p`, and set `xml:lang` from the voice locale.
   - Update `google_tts.py`, `lecture_voice.py`, `lesson_audio.py`, and `tts.py` to default to English Chirp 3 HD voices (`en-GB-Chirp3-HD-Aoede` / `en-GB-Chirp3-HD-Iapetus`) while keeping Vietnamese (`vi-VN`) for lecture explanations.
4. **Item 4 — Billing & Abuse Controls**:
   - Make `ensure_lesson_open` a no-op (all lessons open), disable trials/payments/signup throttling, and close `/api/v1/auth/signup` once at least one account exists.
5. **Item 5 — Tests**:
   - Rewrite Korean-specific assertions in `tests/test_lesson_seed.py` and `tests/test_lesson_sessions.py` for the 42 B1 units, remove Hangul/hanja/TOPIK tests, and verify the full suite passes locally.
6. **VM Stack, Caddy & Frontend**:
   - Deploy `/opt/haru-ielts` (`haru-ielts` compose project: `api` 400 MB, `worker` 500 MB, `db` 350 MB, `redis` 64 MB) and configure daily GCS backup under `backup-ielts/`.
   - Build `DuTi2201/haru-ielts-journey` with `VITE_API_BASE_URL=https://ielts.34-9-216-231.sslip.io`, replace Korean/TOPIK UI labels with English/IELTS, hide switched-off screens, and serve via Caddy under `ielts.34-9-216-231.sslip.io`.
7. **Item 6 — Mechanical Rename (`f9a2b4c6d8e0`)**:
   - Rename `hangul` → `headword`, `*_ko` → `*_en`, `topik_tip_vi` → `exam_tip_vi` across models, schemas, `scripts/b1/build.py`, `tools/study_page/build_page.py` (and rebuild `tools/study_page/dist/b1-study.html`), seeds, Alembic migration `f9a2b4c6d8e0_rename_ko_fields_to_en.py`, and frontend types, then redeploy.

## What was switched off & completed
* **Korean seed folders & files removed**: `app/seed/nikl/`, `app/seed/exams/`, `app/seed/passages/`, `app/seed/editorial/`, `app/seed/placement/`, `app/seed/images.json`, `app/seed/practice_support.json`, `app/seed/practice_tiers.json`, `app/seed/practice_type_tips.json`, `app/seed/word_icons.json`.
* **Routers detached from `app/api/router.py`**: `topik_bank`, `editorial`, `daily`, `chats`, `real_exam`, `billing`, `admin_abuse`, `onboarding`, `audio.corpus_router`, `writing`, `conversation`, `conversation_history`, `presentation`, `debate` (all service modules in `app/services/` and router files in `app/api/routers/` kept intact per owner instruction).
* **Celery beat schedules disabled in `app/core/celery_app.py`**: `reconcile-billing-orders`, `discover-editorial-candidates` (kept `reset-daily-ai-quota` and `backup-database` with configurable `BACKUP_GCS_PREFIX=backup-ielts`).
* **Writing limits & word count**: `writing_task` in `scripts/b1/build.py` updated to `{"min": 30, "max": 90}` words; `app/services/essay_check.py` switched to English word counting (`count_words`).
* **Migrations (`e8f1a3c5d7b9` & `f9a2b4c6d8e0`)**:
  - `e8f1a3c5d7b9_english_ielts_seed_cleanup.py`: deletes Korean `editorial.editorial_source`, `billing.product_setting`, and TOPIK `content.question_type` rows, seeds IELTS `question_type` rows, and adds `ielts65` / `b1` to `profile_goal` enum.
  - `f9a2b4c6d8e0_rename_ko_fields_to_en.py`: renames `hangul` → `headword`, `*_ko` → `*_en`, and `topik_tip_vi` → `exam_tip_vi` across PostgreSQL tables (`content.lesson`, `content.vocab_item`, `content.grammar_point`, `content.question_type`, `content.exam_passage`, `content.exam_item`, `editorial.editorial_article`, `editorial.editorial_candidate`, `audio.text_audio`, `corpus.corpus_item`, `public.error_log`) and forces startup sync to re-populate `content.lesson.practice` JSONB with renamed keys.
* **Voices**: Updated `app/core/config.py`, `app/services/azure_tts.py`, `app/services/google_tts.py`, `app/services/text_audio.py`, `app/services/tts.py`, `app/services/landing_audio.py`, and `app/schemas.py` so Azure TTS accepts `en-GB-*Neural` / `en-US-*Neural` (default `en-GB-SoniaNeural` / `en-GB-RyanNeural`) and skips `korean_g2p` for English voices, Google Chirp defaults to `en-GB-Chirp3-HD-Iapetus` / `en-GB-Chirp3-HD-Aoede` (preserving Vietnamese lecture voice), and `text_audio.check_text` validates English text.
* **Billing & Abuse Controls**: Disabled payments, trials, and signup abuse throttling in `app/api/deps.py` and `app/api/routers/auth.py`; `/api/v1/auth/signup` is closed (`403 registration_closed`) once the single owner account exists.
* **Tests**:
  - **Before adaptation**: `1452 passed, 151 failed, 171 skipped, 17 errors` (plus 6 collection errors on deleted Korean seed modules).
  - **After adaptation & rename**: `1467 passed, 0 failed, 176 skipped, 0 errors` (`428 subtests passed`).
  - Rewrote `tests/test_lesson_seed.py`, `tests/test_lesson_sessions.py`, `tests/test_sentence_building.py`, `tests/test_feathers.py`, `tests/test_mistake_book.py`, `tests/test_lesson_audio.py`, `tests/test_lesson_images.py`, `tests/test_image_reuse.py`, `tests/test_lecture_slides.py`, `tests/test_grammar_graph.py`, `tests/test_coach.py`, `tests/test_vocab_priority.py`, `tests/test_lesson_api.py`, `tests/test_learner_voice.py`, `tests/test_dictation.py`, `tests/test_essay_check.py`, `tests/test_google_tts.py`, `tests/test_azure_korean_voice.py`, `tests/test_text_audio.py`, `tests/test_audio_sharing.py` for the 42 B1 units and English voices.
  - Deleted 12 purely Korean seed/router test files: `test_topik_bank.py`, `test_topik2_picks.py`, `test_real_exam.py`, `test_passages.py`, `test_daily_reading.py`, `test_placement.py`, `test_placement_cat.py`, `test_foundation_split.py`, `test_review_lesson.py`, `test_editorial_card_merge.py`, `test_practice_tiers.py`, `test_chats.py`.
* **Mechanical Rename (Commit 6)**: Renamed `hangul` → `headword`, `*_ko` → `*_en`, and `topik_tip_vi` → `exam_tip_vi` across models, schemas, services, routers, `scripts/b1/build.py`, `tools/study_page/build_page.py`, `tools/study_page/dist/b1-study.html`, `app/seed/lessons/b1-*.json`, `app/seed/exercises/b1/*.json`, tests, and frontend TypeScript types/components.

## What exists
* `scripts/b1/` — the source of the B1 course (see its README). `build.py` writes
  `app/seed/lessons/b1-*.json` (42 lessons) and `app/seed/exercises/b1/` (1,236 exercises).
  Every unit ends with its own reading (a short passage, one choice question and two True/False/Not Given),
  a short writing task with a frame, a checklist and a model, a dictation and a speaking task (`scripts/b1/skills.txt`).
  28 grammar units, 85 cards; 14 vocabulary units, 1,060 words and phrases; 101 sittings.
* `tools/study_page/` — builds one self-contained HTML page from the seed, so the course can be
  studied before the app is deployed (cards, questions, dictation with the browser's voice, speaking
  prompts with a timer and a model answer; progress kept in the browser).
* Design document (owner's copy): "Haru English — Đánh giá & bản thiết kế lộ trình IELTS Academic 6.5".

## Content rule
From a book we take the syllabus only: unit titles, page numbers, word lists. Explanations, examples,
questions and model answers are written for this course; each lesson sends the learner to the book's
own exercises. Do not paste book exercises, reading passages or audio scripts into the repository.

## Checked / not checked
* Checked: `load_all()` of `app.services.lesson_seed` reports 42 lessons and no problems; the
  sitting tests of `tests/test_lesson_sessions.py` pass (≤ 24 core words, ≤ 3 cards per sitting).
* Checked: the full test suite passes (`1467 passed, 176 skipped, 0 failed, 0 errors, 428 subtests passed`).
* Checked end-to-end on live `https://ielts.34-9-216-231.sslip.io`:
  - `/healthz` returns `{"status":"ok","environment":"production"}` on both `https://ielts.34-9-216-231.sslip.io/healthz` and Korean `https://34-9-216-231.sslip.io/healthz`.
  - Owner account (`vuvanduong802@gmail.com`) logs in with existing credentials; `/api/v1/auth/signup` is closed (`403 registration_closed`).
  - `/api/v1/lessons` lists all 42 B1 units in order (`sort_order` 1..42).
  - Unit 1 (`b1-u01-present-simple-present-continuous-stative-verbs`) opens with renamed fields (`headword`, `example_en`, `exam_tip_vi`), MCQ (`B1U01Q1`), sentence-building (`B1U01B1`), fill-in (`B1U01F1`), dictation (`B1U01D1` with English TTS `/api/v1/audio/text`), speaking (`B1U01S1`), reading (`B1U01R1`), summary (`B1U01R2`), topic sentence (`B1U01T1`), and writing (`B1U01W1`, 30–90 words, graded by Gemini at `/api/v1/lessons/1/essays/B1U01W1/checks`).
  - SRS review (`/api/v1/progress/reviews` + `/api/v1/me/review-queue`) schedules B1 cards for the next day (`interval_days: 1.0`) and offers them when due.
  - Daily GCS backup (`python -m app.services.db_backup backup`) writes 57 tables (`backup-ielts/2026-11-10/manifest.json`).
  - Memory after deployment (`free -m`): 3,924 MB total, 1,832 MB used, 2,092 MB available, 49 MB swap (no swap pressure).
* Unit placement of phrasal verbs, prepositional phrases, word patterns and word families is now
  checked against the book: the fourteen unit opening pages were read from the PDF as images and
  typed into `scripts/b1/book_units.py`. That check moved 111 items to another unit (the earlier
  OCR-based placement was wrong far more often than the 42 it had flagged), added three items the
  lists lacked (`by credit card/cheque`, `ask (sb) about`, `accuse sb of`) and replaced the word
  family `identify` with the book's `identical`. `unverified` is empty. Run
  `python3 scripts/b1/book_units.py` to check again; never run `assign_units.py`.
* Preposition questions: `ALSO_OK` in `build.py` lists prepositions that would also be acceptable in
  the example sentence and are never offered as wrong options (72 items reviewed by hand, once).
  Phrasal-verb questions show the meaning wanted, because several particles make a real verb.
* Writing tasks set `limits` to 30–90 words (`writing_task` in `scripts/b1/build.py`) and `essay_check.py` counts English words.
* The readings and model texts are written for the course and have not been read by a second person.
* Nothing has been read by a second person yet.

## Known debt
* Schema field names have been renamed (`headword`, `title_en`, `example_en`, `prompt_en`,
  `model_answer_en`, `exam_tip_vi`).
* Unmounted service modules in `app/services/` (`editorial`, `daily`, `real_exam`, `onboarding`, `conversation`, `presentation`, `debate`) are kept in the repo per owner instruction while their routers are detached from `app/api/router.py`.
* Pronunciation is judged by Gemini listening; Azure Pronunciation Assessment (en-US only for
  prosody) is not wired in. Azure is used for English TTS (`en-GB-SoniaNeural`, `en-GB-RyanNeural`).

## Next steps, in order
1. Done 2026-11-10: adapted and deployed to `haru-vm` (`https://ielts.34-9-216-231.sslip.io`).
2. Done 2026-11-10: unit placement checked against the book pages (`scripts/b1/book_units.py`), merged `content/b1-methods` into `feature/b1-boot` & `main` and reloaded B1 seed (1,236 exercises).
3. Per-unit skills links for B1, still missing: Mindset for IELTS Foundation units, British Council
   B1 listening, longer listening than the two-sentence dictation, a Task 1 chart task. The teacher's methods are folded into B1
   (summary, topic sentence, paragraph frame, speaking sets): see `docs/METHODS.md`, which also holds the Task 1 and Task 2 rules for B2.
4. Destination B2 the same way (28 units; grammar is the odd units), then four C1&C2 grammar units
   (11 Conditionals, 17 Clauses, 19 Complex sentences, 21 Noun phrases).
5. IELTS question types, one Cambridge test as the model for the computer-style mock screen,
   the calibrated writing and speaking markers.

## Where the learner's materials are
On the owner's Mac: `~/Downloads/Ielts_Giáo trình` (Destination B1/B2/C1-C2, Cambridge IELTS 17–21
with audio, Mindset Foundation, Complete IELTS 5–6.5, Official Cambridge Guide, Cullen's books)
and `~/Downloads/Pre_IELTS_thầy Minh` (a Vietnamese teacher's foundation course notes).
The B1 book is a scan without a text layer: OCR it (tesseract, 200 dpi) before reading it.

## Log
* 2026-11-10 — baseline forks pushed; B1 course generated and validated; study page added.
* 2026-11-10 — `docs/DEPLOY_PROMPT.md` (brief for the agent that deploys to the VM); a reading and a
  writing task for each of the 42 units; second pass on unit placement; safer wrong options.
* 2026-11-10 — branch `content/b1-methods` (on top of `feature/b1-boot` at bcc6042): unit placement
  checked against the book pages; per unit a passage summary (`R2`) and a topic-sentence question
  (`T1`); paragraph frame in every writing task; Part 1/2/3 speaking sets for the 14 vocabulary
  units (`S2`–`S4`); `docs/METHODS.md`; study page rebuilt and opened once in headless Chrome
  (all 1,236 exercises render, no script errors). `load_all()`: 42 lessons, 1,236 exercises, no
  problems.
* 2026-11-10 — adapted backend & frontend for English/IELTS, upgraded VM to `e2-medium` (4 GB RAM), deployed `haru-ielts` stack and `https://ielts.34-9-216-231.sslip.io`, completed mechanical rename (`hangul` → `headword`, `*_ko` → `*_en`, `topik_tip_vi` → `exam_tip_vi`), merged `content/b1-methods` into `feature/b1-boot` & `main`, regenerated B1 seed (42 lessons, 1,236 exercises) and `b1-study.html`, reloaded B1 seed on live VM, full test suite passing.
* 2026-11-10 — fixed lesson lecture audio synthesis for English/IELTS:
  * Hybrid bilingual voicing: English runs voiced by Azure Neural (`en-GB-SoniaNeural`, `SAMPLE_RATE = 24000`), Vietnamese runs voiced by Google Chirp 3 HD (`vi-VN-Chirp3-HD-Iapetus`), with Chirp fallback if Azure fails. Cache keys include `azure_tts.spec()`.
  * Latin language classifier in `lecture_voice.py` (`_split_paragraph_latin`): splits Latin text into English target runs vs Vietnamese explanation runs using syllable structure and clause context; trailing ellipses stripped to '.' for Azure so no end-of-utterance hallucinations while preserving 700ms repeat gap.
  * Formula and notation cleaners in `lesson_audio.py` (`TEMPLATE_VERSION = tpl-v3`): removed 29-second looping glitch by converting table formulas (`+` -> `cộng`, `·` -> `, `, `V-s/es` -> `động từ thêm S hoặc ES`, `V(s/es)` -> `động từ thêm S hoặc ES`, `V3` -> `quá khứ phân từ`, `V-ing` -> `động từ thêm ing`), converted `~~wrong~~ → right` to `không nói wrong, mà nói right`, eliminated duplicate `buổi 1: Buổi 1`, expanded `(v)`, `(n)`, `(adj)`, `(adv)` to full Vietnamese words, and expanded `sb` -> `somebody`, `sth` -> `something`.
  * Added `tests/test_lecture_english.py` (11 tests). Full suite passing (1,479 passed, 176 skipped).
* 2026-11-11 — new frame agreed with the owner: Destination B2's 14 grammar units are the main track, B1 becomes the
  fallback layer behind a gate, vocabulary pairs B2 with a filtered C1&C2 list anchored to simple synonyms, following the
  owner's teacher. `docs/WEEK1_PLAN.md` (Vietnamese) is the design for week 1 (module G1, present tenses + education
  vocabulary): 7-day schedule, card-by-card content, 15 screens, iPhone rules, data changes, and the result of an
  independent UI review. Design only: nothing is built, no practice items or answer keys are written yet. Book page
  numbers in it were checked against scans. Book answer keys and Cambridge texts must stay out of the repository.
* 2026-11-11 — branch `content/g1-week1`: content of G1 days 1–4 (`scripts/g1/`, bank `g1`): 4 lessons, 21 cards,
  37 words, 83 exercises; `load_all()` reports 46 lessons, 1,319 exercises, no problems. Seed tests updated for the
  second bank (46 lessons, 1,097 words; a G1 lesson needs no speaking task). The five tests that need sqlalchemy or
  email-validator could not run in the sandbox. Screens: the new kinds are plain `read_match` / `write_essay` for now
  (see `scripts/g1/README.md`); the frontend can restyle them by id prefix (`G1D?I`, `G1D?T`, `G1D?M`). The book-first
  step is a lesson note plus `scripts/g1/book_tasks.json`; the answer sheet screen (M8) and the gate are not built.
  Merging this branch into `main` makes four G1 lessons appear after the B1 list (sort_order 101–104) at the next deploy.


## 2026-11-11 — book exercises, keys and entry test inside the app (branch `content/g1-week1`)
- Owner's decision: put the books' exercises, answers and explanations into the app (private use, private repo). The earlier rule "no answer keys in the repo" is lifted for the books below; keep the repository private.
- All five books of this week were OCR'd (tesseract, ~1,165 pages); the text is not committed (it is scratch, 3 MB). Exercises were typed from OCR and checked against page images where OCR was unsure.
- `scripts/g1/book_items.py`: Destination B2 Unit 1 exercises A–J (96 items) and IELTS Grammar 6.5+ Unit 1 exercises C1–C4 (33 items), each with the book's answer and a Vietnamese reason. Days: 1 → A, B; 2 → G, F, C1, C2, C3; 3 → C, D; 4 → E, H, I, J, C4. Each day gets "Bài trong sách" sittings of at most ~24 items.
- `scripts/g1/entry_test.py`: the book's 50-item entry test (lesson `g1-entry-test`, sort_order 100) with the unit to study for each wrong answer.
- Seed now: 47 lessons, 0 problems. Five tests still fail only in the sandbox (no sqlalchemy/email_validator).
- Not yet typed in: Grammar 6.5+ Unit 1 listening (needs audio), Unit 3 exercises, B2 Unit 18 and C1&C2 Unit 2 exercises, IELTS Vocabulary 6.5+ units 1/5/21/22, Cambridge 18 Test 1.

## 2026-11-11 (later) — days 5–6, Grammar Unit 3, charts
- Added `scripts/g1/days56.py` + `vocab_day()` in `scripts/g1/build.py`: Day 5 (school, exams, 7 study phrasal verbs) and Day 6 (collocations, word families, 9 C1 anchor words: assess, baffle, plausible, speculate, presume, grasp, notion, dilemma, query) with Destination B2 Unit 18 exercises A–I and the book's key (key p. 244). Day 7 (reading/listening on Cambridge 18) is not written yet.
- Added IELTS Grammar 6.5+ Unit 3 exercises C1 (wrong verbs only), C2 (chart), C3, C4 to Day 3.
- Chart exercises use the seed's native `chart` stimulus (`CHARTS` in `scripts/g1/book_items.py`); the bar values were read from the printed charts and rounded (noted in each chart). Unit 3 C2 item 6: the key was unclear in OCR, so the reason says `caught up with` and the chart shows women still slightly below men.
- Seed: 49 lessons, 388 G1 exercises, 0 problems. Five tests still fail only in the sandbox (no sqlalchemy/email_validator).
- Still not typed: Grammar Unit 1 listening (audio), C1&C2 Unit 2 exercises, IELTS Vocabulary 6.5+ units, Cambridge 18.

## G1 Ngày 7: Destination C1&C2 Unit 2 (Thinking and learning), lớp nâng cấp của B2 Unit 18
- Bài A–O của sách (có đáp án trang 282) nằm trong app, bài `G1D7K…`. Lõi: từ chủ đề, kết hợp từ, biến đổi từ. Cụm động từ và thành ngữ (E, F, G, L) nằm ở buổi riêng "Mở rộng không bắt buộc" theo bộ lọc của thầy (ẩn mặc định được).
- Từ C1 được neo vào từ B2 đồng nghĩa (plausible→reasonable, baffle→confuse, assess→evaluate...).
- Cho agent màn hình: cuối bài từ vựng gộp B2+C1&C2, cho học viên tick 5 đến 10 từ thích nhất và gõ 1 đến 2 câu của riêng mình (thầy nhấn mạnh bước này); buổi "Mở rộng không bắt buộc" cho phép ẩn.
- Nguồn: `scripts/g1/day7.py`; chạy lại `python3 scripts/g1/build.py`. Lesson sort_order 107.

## G1 Ngày 8–9 + kiểm tra tích hợp Ngày 1–7
- Ngày 8 (Complete IELTS 5-6.5 Unit 1): bài đọc "Australian culture and culture shock" (3 + 6 + 7 câu, đáp án sách), problem/trouble, affect/effect, percent/percentage, câu mở đầu Writing Task 1 (gõ từ, không chấm). Chưa có: Listening (cần file âm thanh), Speaking, so sánh tính từ (để dành Unit 11 của B2).
- Ngày 9 (Cambridge IELTS 18 Test 1 Passage 1, "Urban farming"): 13 câu, đáp án trang 120; gõ lại 7 câu điền. Chưa có: Listening Part 1 (script OCR hai cột bị lẫn, cần dựng lại từ ảnh; cần âm thanh).
- Bài đọc nhiều câu dùng `read_passage` (đoạn văn + câu hỏi), đúng/sai/không có thông tin theo thứ tự cố định True, False, Not Given.
- Ngày 5–9 có thêm bài "Câu của tôi" (gõ hai câu của chính mình với từ vừa học), cuối ngày.
- Từ C1 khó chỉ để nhận ra gắn priority `recognize`; ngưỡng core nâng lên 1200.
- Nguồn: `scripts/g1/day89.py`; `python3 scripts/g1/build.py`.
- Ngày 10 (IELTS Vocabulary 6.5+ Unit 1, Human nature): tính từ tính cách (tích cực/tiêu cực, self-/well-, tiền tố phủ định), personality/character/characteristic, bài đọc popular và well-liked (7 câu TFNG), tìm từ đồng nghĩa (paraphrase). Chưa đưa vào: bài nghe và Test practice Part 4 (cần âm thanh). Còn lại của Vocabulary 6.5+: Unit 5, 21, 22 (tuần 1 của thầy có cả ba).

## G1 Ngày 1–7: chuỗi học và tên buổi (sửa theo kiểm tra tích hợp)
- Tên buổi sách giờ nói rõ nó luyện gì: «Luyện theo sách · B2 Unit 1 · Khoanh từ đúng (+1)» (ngày ngữ pháp), «Tiếp nhận / Rèn luyện · …» (ngày từ vựng).
- Ngày 3 đã đúng nguồn: hiện tại hoàn thành nằm ở B2 Unit 1 (bài C, D) cùng Grammar 6.5+ Unit 3. B2 Unit 3 là Past time, thuộc tuần ngữ pháp sau, không đưa vào đây.
- Ngày 5–6 (B2 Unit 18): «Đọc trước B2 · giải nghĩa và liên tưởng» (mỗi từ có dòng «Nhớ: …», file `scripts/g1/assoc.py`) → Tiếp nhận → Vận dụng (câu của tôi) → Rèn luyện → Ôn tập (Ngày 6 ôn từ Ngày 5).
- Chín từ C1 chuyển từ Ngày 6 sang đầu Ngày 7. Ngày 7: Làm quen C1 (28 thẻ, neo vào từ B2) → Tiếp nhận → Vận dụng → Rèn luyện → Ôn tập (từ Ngày 5–6) → Mở rộng không bắt buộc (cụm động từ, thành ngữ).
- Bài ôn tập tự sinh từ câu ví dụ của từ (bỏ từ ra, gõ lại), id `G1D{n}O{ngày}-{k}`. Việc nhắc ôn cách quãng theo lịch vẫn do hệ thống thẻ ôn chung của app; chưa kiểm tra trong repo này.
- Hai file mp3 Cambridge 18 Section 1 (Part 1, Part 2) đã nhận nhưng chưa dùng: app chỉ có audio kiểu `turns` (lời thoại đọc bằng giọng tổng hợp), và môi trường này không có công cụ nhận dạng giọng nói để lấy script.

## G1 Ngày 11: Cambridge IELTS 18 Test 1, Listening Part 1 (Transport survey)
- 10 câu nghe (`G1D11L1`, loại `listen_interview`, lời thoại 41 lượt có nghĩa tiếng Việt) lấy từ script in trong sách (trang 99–100); đáp án khớp bảng đáp án sách (DW30 7YZ, 24th April, dentist, parking, Claxby, late, evening, supermarket, pollution, storage). Gõ lại 10 câu ở bài `G1D11KLT-*`.
- Âm thanh: app đọc lại script bằng giọng tổng hợp. Hai file mp3 Part 1 và Part 2 đã nhận nhưng app chưa phát được file riêng; muốn dùng mp3 gốc cần thêm trường âm thanh cho bài nghe (việc của agent giao diện/backend).
- File phân tích audio của AI khác (mốc thời gian, JSON riêng) chưa dùng: mốc thời gian chưa kiểm chứng; chỉ đối chiếu được độ dài file Part 1 (431,29 giây). Part 2 (câu 11–20) chưa đưa vào; script của sách có sẵn, làm tiếp khi cần.

* 2026-11-11 — **Lesson 44 (G1 day 1) as the quality reference.** Read `docs/QUALITY_LESSON44.md` first (what changed, on what
  evidence, the automated gates, what is NOT proven). Backend: `SessionSeed.lecture` + `lesson_audio.build_authored_lecture`
  (hand-written lectures in `scripts/g1/lecture_d1.py`), `shadow_runs` in `/lecture-slides`, one-voice English lines and
  word-count repeat gaps in `lecture_voice`, template `tpl-v4` (every lecture is recorded again on first play), `azure_pron` +
  `POST /me/speech/assess`, events `lecture_complete` / `lecture_replay` / `say_score`. Frontend (`haru-ielts-journey`, branch
  `feat/lesson44-quality`, merged into `main` on 2026-11-11 as 88db75e): `LectureScenes.tsx`, scored
  `SayStep`, `Ko` now tags English, `/preview/lecture`. Deploy notes: the VM shell exports the Korean stack's
  `POSTGRES_PASSWORD`; run compose for this stack as `env -u POSTGRES_PASSWORD docker compose -f deploy/docker-compose.ielts.yml
  --env-file /opt/haru-ielts/compose.env up -d --no-deps api worker` (without it the API cannot reach its database; this caused
  about three minutes of failed requests on 2026-11-11). Frontend build: `/opt/build/journey` with `oven/bun:1`, copy
  `.output/public` to `/opt/haru/mcp/ielts-site` (previous build kept in `ielts-site.prev44`). Six tests that count 42 B1
  lessons fail on `main` since the G1 lessons were added and still need updating. To do the same for days 2-4: write
  `lecture_dN.py`, add scenes as needed, keep the gates.

* 2026-11-11 (evening) — Lesson 44 review round 2 (six points from the owner). (1) After a lecture ends, `SlideLecture` shows
  a panel with a 10-second countdown ("Chuyển ngay" / "Ở lại" / "Nghe lại"): in the whole-lesson tab buổi 1 goes on to buổi 2
  (autoplay requested), the last buổi goes to Từ vựng, then Ngữ pháp, and only then the exercises; in the 15-minute sittings it
  goes to the next step of the sitting. The closing lines of the audio and the end slide now say the same. (2) Buổi 2 opens on
  its own title slide with a short hook; the examiner's question is spoken while the question card is on screen. (3) The name of
  the teacher is gone from every learner-visible string (narration, "Lời thầy Minh" label, grammar-card quotes now "Trích: «…»",
  `source` fields); quotes stay verbatim. (4) `tense_timeline` draws one time axis (Quá khứ · Hiện tại · Tương lai) with a
  dashed present line through four lanes. (5) New scene `speaking_answer`: a three-sentence Speaking Part 1 answer to "Do you
  play any sports?" (answer, time, habit) after the one-line "Yes, I do." is shown as too short. (6) New scene `sentence_forms`
  in buổi 1: how to build affirmative, negative and question forms (he/she/it + s, spelling of -s, does/doesn't + base verb,
  short answers) on one sentence, Minh cycles to school. Title slides of authored lectures carry their own words. Buổi 1 is
  6.99 minutes by the length gate (limit 7.0): any addition needs a cut. Deployed; the frontend in `main` (a379bdb). The
  deployed `/preview/lecture` data (`lecture-preview-data.json`) was regenerated on the VM from the new lectures but is NOT in
  git (stale in the repo). Tests run on the VM: `docker compose … run --rm --no-deps -v …/tests:/srv/tests -v …/scripts:/srv/scripts
  -v …/app:/srv/app api sh -c "pip install pytest; python -m pytest …"` (workdir is `/srv`; the image has no pytest and the
  local sandbox has no dependencies). 135 pass in the five lecture test files.

## 2026-11-11 (night) — Lesson 44 round 3: content follows the books
- Grammar of G1 D1 rewritten in the books' shape (OCR of Destination B2 U1 pp.6-7, IELTS Grammar 6.5+ U1 pp.2-3, C1&C2 U1): 8 cards = formula + -s/-es spelling, uses table (5 of B2 + 3 of G65), frequency adverbs + position + time phrases (at/on/in), subjective truth, question forms + 7 common errors, four answers to one question, emphatic do/does, quick contrast with present continuous. Teacher's angles kept but condensed.
- Vocabulary 6 -> 24 words (sitting 1: 10, sitting 2: emphasise, sitting 3: 13 from the books' own texts). pos uses X for adverbs/phrases (schema allows N/V/A/X only).
- Exercises: G65 C1+C2 moved from day 2 to day 1; added C1&C2 U1 ex A (16) and B (15, time expressions), key p.281; 8 own B2-level items on adverb position/questions/uses. Book sittings are now 4.
- Lectures: length gate lifted to 15.5 min (S1 15.3, S2 8.3); new scenes `ref_table` and `fix_pairs` (frontend LectureScenes.tsx). Lecture quoted words unchanged (2 verbatim quotes).
- Not verified: audio actually heard after regeneration; visual check of the new scenes on /preview/lecture (preview JSON on VM is stale, not in git).

## 2026-11-11 (night) — Lesson 44 Grammar tab: UI/UX + pedagogy review (no code changed yet)
- Two independent reviewers (IELTS teacher/linguist A, senior product+UI/UX B), 2 rounds of cross-critique. Raw reports: `docs/review/lesson44-grammar-ui/{A1,A2,B1,B2}.md`. Final synthesis is a Claude Doc (see chat).
- Uses table already follows the teacher's 5 merged groups (commit "uses table follows the teacher's five merged groups"); lecture places it after Experiment 1.
- VERIFIED root cause of wrong card order: `content.grammar_point` for lesson 44 has ids 88–90 (old seed: "coi là thật", "hỏi thì này", "do/does") and 107–111 (new seed). Seed upserts by `pattern`, keeps old ids; API (`content.py` ~617) and `feathers.py` (~92-96, 226) order by `id`; no position column. Fix = add `position` column (migration) + `ORDER BY position, id`; rerunning seed does NOT fix it.
- Data risk: seed deletes ItemState/ErrorLog/GrammarCompetency of cards that are renamed/merged/moved (`lesson_seed.py` ~1728-1732).
- Decided direction (pending user go-ahead): 8 cards → 7 (6 core + 1 extension), 4 steps (Cấu tạo 2, Khi nào dùng 2, Hỏi & đáp 2, Mở rộng 1). Formula always open (drop WhyBox hiding it), `~~` → <del> in Rich.tsx INLINE, TabBar bottom padding, 1 retrieval question per card gating "Đã hiểu".
- Priorities: P0 ≈3.5d (formula open, ~~, position col, bottom padding, split card-7 examples), P1 ≈6d (merge/move cards, frequency card trim, error table, topic step chips), P2 ≈6–8d (SRS-linked quick check, frequency scale, -s/-es audio, type scale + axe).
- Open decisions for the user: accept losing ItemState for changed cards vs migration (+1–2d); 7 vs 6 cards; strictness of retrieval vs 15-min sitting.
- Not verified: live page not opened by agents; no contrast measurement; TTS reading of /ɪz/ untested.

## 2026-11-11 (night) — Lesson 44 Grammar tab rebuilt (user approved: lose old history, 7 cards, 1 check/card)
- Backend: `content.grammar_point.position` (migration a7c3e9d1b5f2) + `check_item` JSONB (b8d4f0a2c6e3); all `ORDER BY GrammarPoint.id` → `(position, id)`; seed writes position from list index and `check` from the card's first Q/I item (right option first). Deploy order matters: build image → `alembic upgrade head` → `up -d`.
- Day 1 is now 7 cards / 4 steps: 1 công thức (+be), 2 thêm -s/-es + cách đọc, 3 cách dùng (5 groups, merged with "coi là thật"), 4 tần suất (compact; at/on/in kept as one line), 5 câu hỏi + lỗi (9 rows), 6 hỏi thì này đáp thì khác, 7 mở rộng (do/does, lịch cố định). The present-simple-vs-continuous card is gone from Day 1 (Day 2 covers continuous); its lecture scene was removed. Old cards 88/90/111 and their ItemState were deleted by the seed (accepted).
- Frontend (journey 37353cb): rule/usage block always open above the examples (no more WhyBox hiding it); `~~x~~` renders as <del> (Rich.tsx); chips moved to the card head; tip is a visible block; `SelfCheck` (1 MCQ, shuffled stably per card) gates Chưa chắc/Đã hiểu — wrong answer auto-marks "Chưa chắc"; "Liên hệ với các mẫu khác" (WhyBox) only appears when a card has contrasts/links/source.
- Not done (P1/P2 left): tab chips still "Mẫu 1–2" (needs data-driven step names), error table 6/4 fold, ✗/✓ icons in table, frequency scale widget, -s/-es audio buttons, SRS due-date display, type-scale tokens, axe/contrast check. The B1 note about the floating "Tiếp" pill overlapping is partly a mid-scroll effect of the floating TabBar; Shell already pads the bottom (tabbar-h + 2.5rem), only `scroll-mb` was added on cards.
- Not verified visually: no login in this sandbox, so the new card layout was checked by tsc (no errors in changed files; unrelated pre-existing errors in admin/billing) and build only. Sitting-1 lecture length not re-measured beyond the gate (173 tests pass).

## 2026-11-11 (night) — Lesson 44 grammar tab, P1 done
- `grammar_point.step_vi` (migration c9e5a1b3d7f4) + ` step:` line in days.txt; `feathers.partition(..., grammar_steps)` names a 2-card tab by its step when both cards share it: "Cấu tạo · Mẫu 1–2", "Khi nào dùng · Mẫu 3–4", "Hỏi & đáp · Mẫu 5–6", "Mở rộng · Mẫu 7". Other lessons unchanged.
- Rich.tsx: 2-column tables render as one compact list (frequency scale, 5 uses groups); a `Sai | Đúng | Vì sao` table renders as ✗/✓ pairs (words as well as colour), first 6 shown, rest behind "Xem thêm N lỗi".
- Deployed (journey a27f320, backend 8678741). Targeted suites 183 pass; `tests/test_feathers.py::ChapterTests::test_lessons_by_chapter_and_constellation` fails only because G1 lessons were added (legacy count of 42 B1 lessons), `test_account_security` needs a DB.
- Still open (P2): SRS-linked due date after "Đã hiểu", frequency scale widget, -s/-es audio buttons, type scale + axe/contrast, live visual check (no login in the sandbox).

## 2026-11-11 (night) — Lesson 44 card 3 (cách dùng) redesigned
- Rich markup added in `Rich.tsx` `toBlocks` (usable in any `usage_context_vi`): `> text` = pull-quote (yellow panel, « » stripped), `### n · Title · English label` = numbered group card whose following lines are the explanation and `ex: EN = VI` example rows, `!text` = note callout.
- Card 3 now: teacher's headline quote («Ngôn ngữ tồn tại để phục vụ …»), the "Ngữ pháp nó không rạch ròi…" intro, five group cards (repeated actions; exaggeration; permanent situations (relative); states/beliefs with the three answer tenses; facts/truths incl. the lying example), and a since/for note. The 5-row table, "Hộp của sách" comparison and "dùng thêm" paragraph were dropped at the user's request. `meaning_vi` is now short ("Năm nhóm cách dùng, gộp lại theo bản chất").
- Lecture: the truth scene says the new headline verbatim; the test now collects every «…» in Day 1 cards (2 expected) instead of "Trích:" lines. `scripts/g1/build.py` must be re-run after editing lecture_d1.py (the lecture is baked into the seed JSON).
- Deployed (journey cb551d3, backend 8f48e46). Not seen on screen (no login in the sandbox).

## 2026-11-11 (night) — Rich markup for visual cards (card 4 frequency redone)
- `Rich.tsx` `toBlocks` now also understands: `## heading`, `%90 · words` rows (frequency scale with bars), `chips: a; b; c`, `prep: at | label | examples` (big preposition badge cards), inline `==highlight==`; earlier: `> quote`, `### n · Title · EN` + `ex: EN = VI` group cards, `!note`. Use them in any `usage_context_vi`. Body text sizes raised (15px, group 14.5px, examples 15.5px).
- Card 4 (tần suất) uses all of them. Verified by server-side render of the stored text (1 scale, 3 group cards, 3 prep cards, 4 highlights, 4 headings, no raw markup). Deployed journey after d06ed21, backend after the days.txt rebuild. Browsers must hard-reload (Cmd/Ctrl+Shift+R): a tab opened earlier keeps the old JS and shows the raw markup.
- Cards 1, 2, 5 still use plain tables/paragraphs; candidates to convert next.

## Day 1 thẻ 1, 2, 5, 6 đồ họa hóa
- Rich.tsx: thêm `pat: nhãn | a + b + c | ví dụ` (ô công thức nhiều màu), `tl: mốc | thì | câu` (trục thời gian), `ask: câu hỏi` (bong bóng); huy hiệu `prep:` rộng hơn (+ s, y → ies, /ɪz/).
- days.txt: thẻ 1 công thức bằng ô ghép; thẻ 2 dùng prep cho -s/-es và ba cách đọc; thẻ 5 bốn kiểu câu hỏi + bảng Sai/Đúng; thẻ 6 bong bóng câu hỏi + trục thời gian bốn thì.
- Thẻ 7 (mở rộng) cũng đồ họa hóa: cặp Bình thường / Nhấn mạnh bằng ô công thức, thẻ biểu tượng cho lịch cố định (icon line cửa hàng, xe buýt, trường học), khung "Sắp học".
- `prep: @store|@bus|@school | …` hiện icon lucide trong huy hiệu thay cho emoji (BADGE_ICONS trong Rich.tsx).

## P2 (Day 1 grammar)
- GrammarCards: sau Đã hiểu / Chưa chắc hiện "Đã ghi · ôn lại hôm nay / ngày mai / sau N ngày" lấy từ `due_at` của POST /progress/reviews (hàm dueLabel).
- `prep:` có trường thứ 4 tùy chọn = chữ đọc to; nút loa dùng speakKorean (giọng thiết bị). Thẻ 2 có nút nghe cho -s/-es và /s/ /z/ /ɪz/.
- Chữ dưới 12px trong GrammarCards/Rich nâng lên text-xs. Token ink-2 đã ≥ 4.5:1 theo styles.css.
- Không làm: cột hẹp trên màn rộng (LessonShell đã lg:max-w-960, ảnh chụp là cửa sổ hẹp); TabBar nổi che nội dung khi cuộn là thiết kế, Shell đã chừa chỗ ở đáy.
- Chưa làm: axe tự động và kiểm tra bằng mắt trên trang thật (sandbox không đăng nhập được).

## Đầu trang bài học gọn lại
- days.txt: dòng `can: a; b; c` sau `goal:` của mỗi ngày G1; build.py dùng nó làm ghi chú "Mục tiêu của ngày" (mỗi ý một gạch đầu dòng); `goal:` vẫn là summary.
- lesson.$id.tsx: nhãn "G1 · Ngày 1" tách thành viên thuốc, tên bài là tiêu đề; bỏ tên chủ đề lặp ở dòng "Cấp độ"; mục tiêu 2–4 dòng ngắn (≤90 ký tự) hiện thành danh sách dấu tích, bài khác vẫn đoạn văn như cũ.

## Soát bài tập theo từng dạng (hai agent A, B)
- Báo cáo: docs/review/exercises-ui/A.md (đề/đáp án/13 khung Viết, kèm A_audit.py chạy lại được) và B.md (UI/UX từng dạng).
- Kết luận: lỗi cả ở dữ liệu lẫn trình bày. 222/381 bài điền từ có lỗi đề: câu gốc sai của sách không có trong dữ liệu, ngân hàng từ nằm cụt trong instruction, nghĩa tiếng Việt chỉ hiện sau khi chấm; 13 bài Viết chỉ có 2 khung chung.
- Dữ liệu: scripts/g1/exercise_polish.py (chạy cuối build.py) thêm kind/task_vi/situation_vi/bank, gợi ý động từ trong ngoặc cho 10 bài sửa thì, rút gọn I've/they're và -ise/-ize vào accepted; scripts/g1/writing_scaffold.json = khung riêng cho từng đề Viết (frames, framework_vi, avoid_vi, common_errors_vi, limits) + checklist riêng + rubric cho 10 bài còn trống; đề D11 hết mơ hồ, bài mẫu D11 bỏ "buses are rare".
- Seed model (lesson_seed.py): WriteFill có task_vi/kind/situation_vi/original/bank; WriteEssay có frames/useful_vi/avoid_vi.
- Giao diện: ExerciseHead (chip loại bài + tiến độ 3/8 + nhiệm vụ đậm 17px), WriteFill dùng ô gạch dưới nội tuyến và chip ngân hàng từ, WriteEssay có khung câu bấm để chèn, ô viết theo giới hạn, checklist ngay dưới ô viết, thanh đếm từ.
- Chưa làm (xem A.md mục 4): 18 câu gốc sai thật từ sách (cần đối chiếu sách giấy), 14 câu còn thiếu của G1D7KXI, liên kết KLT/KTY với bài nghe/đọc, 22 bài Ôn lại trùng D6/D7, 14 bài "tích cực/tiêu cực" ở Reading.


## Bài 44: rà soát kiến thức (2026-11-11)
Báo cáo: `docs/review/lesson44-knowledge-audit.md`. 17 chỗ sửa trong `days.txt`, `lecture_d1.py`, `book_items.py`, `writing_scaffold.json`, `build.py` (rubric riêng cho M2/M3 qua `lecture_d1.RUBRIC_BY`). Sau khi sửa phải chạy lại `python3 scripts/g1/build.py`. Còn lại: đối chiếu đáp án với sách giấy (xem mục "Chưa kiểm chứng").

Cập nhật 2026-11-12: có ảnh sách. 8 câu gốc sai của Destination B2 tr. 8 bài B đã điền vào `original` (`exercise_polish.KB_ORIGINAL`). Còn thiếu câu gốc: G1D3KU3C1 và G1D4KC4 (cần trang tương ứng), đáp án in (Key tr. 220) chưa có.

### 2026-11-12 · Đối chiếu Destination C1&C2 Unit 1 A/B và Unit 2
- Đáp án in tr. 281-282 khớp với KCA/KCB (Day 1) và XA–XO (Day 7).
- Thêm KCA câu 10 (are you phoning) và câu 14 (headline GIVES); bỏ `'s` sai cho `has` (main verb have).
- Còn lại: C1&C2 Unit 1 bài C–J chưa đưa vào app; Unit 3 key (tr. 283) chưa có đề để đối chiếu.

### 2026-11-12 · Sự cố: IELTS lẫn vào Haru tiếng Hàn (đã sửa)
- Nguyên nhân: ngày 11/11 05:31 mã IELTS bị chép đè vào `/opt/haru/src` (stack Haru Hàn) và hai migration IELTS (e8f1a3c5d7b9, f9a2b4c6d8e0) chạy trên DB `haru`. Haru Hàn vì thế hiện 54 bài B1/G1.
- Đã khôi phục: DB về b7d2f9a4c1e6, xóa 54 bài IELTS (+1220 từ, 106 điểm ngữ pháp) khỏi DB Haru, dựng lại image Haru từ `/opt/haru/src.prev` (mã Hàn). Sao lưu trước khi sửa: `/opt/haru/backup/haru_before_restore_20261112_0144.dump`.
- Các hàng bị migration IELTS xóa (`content.question_type` 12, `billing.product_setting` 11, `editorial.editorial_source` 3) đã nạp lại nguyên văn từ `haru_backup.sql` (md5 khớp bản backup). Đã xóa 2 topic IELTS (id 46, 47), 14 audio TTS tiếng Anh và 14 job tương ứng sinh ra trong DB Haru ngày 11/11 07:55. Các đối tượng GCS của 14 audio đó vẫn còn trong bucket (không xóa).
- QUY TẮC: không chép/rsync code IELTS vào `/opt/haru/*`. Caddy của stack Haru gắn Caddyfile từ `/opt/haru/src.prev/deploy/Caddyfile` (có khối ielts), nên không đổi tên hay xóa `src.prev`. IELTS chỉ triển khai ở `/opt/haru-ielts` (project `haru-ielts`, DB `haru_ielts`).

## 2026-11-12 — Pronunciation course (BBC videos + Azure scoring)
* **What**: Luyện tab → "Luyện phát âm 44 âm" (`/pronunciation`, `/pronunciation/<slug>`). 44 sounds (BBC Learning English "English
  Pronunciation Tips" playlist PLD6B222E02447DC07, intro `fdRmGvmeY1U` shown on the list page) and 6 shadowing videos
  (playlist PLfnpM6ieJmyQ). Each sound page: embedded video (YouTube IFrame API via youtube-nocookie, speed 0.5/0.75/1x, back 5 s,
  fallback link if it cannot play), Vietnamese-learner tip, then practice texts: words, the minimal pair, all words in one go, a
  sentence. Each text: "Nghe mẫu" (TTS) and "Ghi âm" -> Azure score per word (same recorder and `ScoreLine` as the lesson "Nói thử").
  UI says the score is not an IELTS band. Best scores are kept in the browser only (`haru.pron.best.v1`), nothing new in the database.
* **Backend** (`haru-ielts` 94b42c8): `app/seed/pronunciation/sounds.json` (generated by `scripts/pron/build_sounds.py`; words, pairs,
  sentences and tips are our own, video ids from the playlists in playlist order), `app/services/pron_sounds.py` (load, validate, allow-list),
  `app/api/routers/pronunciation.py`: `GET /api/v1/pronunciation` (public) and `POST /api/v1/me/pronunciation/assess` (`sound`, `text`,
  `wav_b64`; signed in; text must be one the course offers for that sound; same `pron` rate limit as `/me/speech/assess`). Tests:
  `tests/test_pron_sounds.py` (5 pass on the VM).
* **Frontend** (`haru-ielts-journey` b750fce): `src/routes/pronunciation.tsx`, `pronunciation_.$slug.tsx`, `components/pron/*`,
  `lib/api/pronunciation.ts`, `lib/pron-progress.ts`; `routeTree.gen.ts` was edited by hand (same shape as `reading`/`reading_.$id`;
  regenerated by the build if it differs). TabBar "Luyện" also matches `/pronunciation`.
* **Deployed** 2026-11-12: site copied to `/opt/haru/mcp/ielts-site` (previous in `ielts-site.prev-pron`), api+worker rebuilt. Checked on
  https://ielts.34-9-216-231.sslip.io: course 200 (44 + 6), pages 200, assess without login 401, and Azure scoring of the sentence for
  /θ/ read by the TTS voice returns accuracy 100. NOT checked: a real learner recording on a phone (needs a microphone) and
  YouTube playback inside the page; the owner should try one sound on the phone.
* **Not done / ideas**: store attempts per learner for a progress screen; the sound-level (phoneme) feedback is only shown as weak words;
  video order in playlist 1 does not follow any textbook order, so the grid groups by sound type instead.

## 2026-11-12 — Lessons 45 and 46 (G1 D2, D3) rebuilt on the lesson-44 pattern
- Pipeline unchanged: `scripts/g1/days.txt` → `scripts/g1/build.py` → seeds. Hand-written lectures: `scripts/g1/lecture_d2.py` (45) and `lecture_d3.py` (46), wired in `build.py` (`n == 2` / `n == 3` reshape + writing rubric). Tests: `tests/test_lesson45_quality.py`, `tests/test_lesson46_quality.py` (pure, no network; the 44 test needs httpx, so run on the VM). No frontend change: scenes reused (ref_table, tense_timeline, sentence_forms, fix_pairs).
- Lesson 45: state verbs follow Destination B2 U1 p.7 (6 groups, "not normally used in continuous tenses", dual-meaning verbs have/think/look/see/be). `always + V-ing` = speaker's emotion; with usually/often "thường không".
- Lesson 46: the teacher's rule "chỗ nào dùng được hiện tại hoàn thành tiếp diễn thì thay bằng hiện tại hoàn thành được" is taught verbatim (quoted in lecture and card) plus a separate exception note (I've been crying vs I've cried; B2 p.7 read vs been reading; ever/never). `since` always perfect; `for` is only a preposition; specific time → past simple.
- Session titles are limited to 70 characters (schema); a longer title silently drops the whole lesson from `load_all` (shows only in `problems`).
- Decisions: follow the teacher's focus only; Cambridge Unit 5 and C1&C2 keys pp.282-285 are for later vocab/past-tense days.
- Pending: IPA from OALD (PRON dicts empty, none typed from memory); reviewer fixes in `docs/review/lesson45-46/` (G1D3KU3C1 lost adverbs needs book p.24 / key p.221, G1D3KG double answers, G1D2KF-2 accepted forms, G1D2KC-2 "see" explanation, page-label sweep); cloze Q and writing M for 45; B2 U1 pp.8-11 exercises (answers "chờ đối chiếu trang 229"); balance session sizes.
- Tests on VM: see the 2026-11-11 note (pip install pytest inside the api container, mount tests/scripts/app/docs).
- 2026-11-12 (evening, rework of 45 after owner review): Day 2 now has 8 grammar cards, formula first (pat:/prep:/chips: tables), last card is a Sai/Đúng errors table; "Hai trục" and teacher quotes removed; learner-facing text names no book/page/teacher (tests: BANNED list in test_lesson45/46). Frontend `sentence_forms` got `persons_plain` and `spelling_title` (frontend bcbdf0d, built and copied to ielts-site, previous in `ielts-site.prev-d45`). NOTE: `step:` is not read by the frontend; the order of lines in `use:` carries "formula first". Audit report with the full redesign proposal (10 cards, tense_timeline for the temporary/now scenes, new `verb_split` and `group_grid` scenes, lesson 44 residues to clean): docs/review/lesson45-46/C-redesign-lesson45.md. Still open: those new scene types, lesson 46 cards as tables, lesson 44 source boxes/quotes.
- 2026-11-12 (night) lecture 45 rewritten as stories (teacher's three beats, no names): S1 = situation (friend asks about sister in Thailand) → one question two answers (tense_timeline with new lanes `always`/`window`) → common point of three sentences → formula → diet example → trend; S2 = complaint (missing `always`) → why usually/often clash with continuous → arranged plans → state verbs. Length is no longer capped (test limit 60 min); first 3 script lines must contain a question. New frontend scene `picture_cards` + `StoryArt.tsx` (20 flat SVG pictures that animate only while their sentence is spoken; `lecture_d2.py` ICON map assigns them); `tense_timeline` answers may carry `icon`. `/preview/lecture` now has tabs "Buổi 45-1/45-2" (data generated from `tests/test_lesson45_quality._lecture`). Not yet done: pictures for lesson 46 and 44; audio of the new script must be regenerated by the normal lecture pipeline.
- 2026-11-12 (night 2) Day 7 (G1 D7, C1&C2 Unit 2) reworked on the teacher's filter: answer keys fixed (XA-1 pessimistic, XD-7 lesson); five sittings (10 thinking verbs / context choice / thinking nouns / education words in full / fixed phrases, phrasal verbs "figure out", "come up with" only recognised); four hand-written lectures in `scripts/g1/lecture_d7.py` wired in `build.py` (`n == 7`), with scenes (ref_table, fix_pairs, picture_cards); `assoc.py` hooks for new words. Frontend (journey repo): animated word icons `StoryArtWords.tsx` + `storyIconForWord` override in `WordPicture`. NOT checked: audio regeneration, voice reading of every line, visual look of the new icons, full VM test suite.
- 2026-11-12 (late night) **Week 1 aligned with the Pre-IELTS syllabus** (Week 1 Education: Present tenses B2 Unit 1 exercises A, B, C, E; Thinking and learning C1 Unit 2 exercises A to D; Cambridge 18 Reading and Listening). Topic renamed "Tuần 1 · Giáo dục (Education)" (entry test + 7 days; titles "Tuần 1 · Ngày N · …", `DAYNO` in `build.py` maps old build day to shown day: 1,2,3,4,7→5,9→6,11→7; slugs unchanged). Days 5, 6 (B2 Unit 18 school vocabulary), 8 (Culture shock, fits Week 10) and 10 (character adjectives, fits Weeks 9 and 11) are not in the syllabus: moved, not deleted, to topic "Bổ trợ · Từ vựng và bài đọc ngoài lịch tuần" (sort_order 200+n, titles "Bổ trợ · …"). Day 7 no longer has the spaced-review sitting of Days 5 and 6. Optional sittings ("Mở rộng không bắt buộc"): Day 3 B2 D and IELTS Grammar 6.5+ Unit 3 C1 to C4; Day 4 B2 H, I, J and the Grammar 6.5+ chart items; Day 5 (old 7) C1 Unit 2 E to O (`OPTIONAL` in `day7.py`). Days 1 and 2 untouched (checked by the owner). Frontend: lesson header regex accepts "Tuần N". NOT done: later weeks of the syllabus (Weeks 2 to 12) are not built; Days 8 and 10 should be placed in Weeks 10 and 9/11 when those weeks are built.

## 2026-11-13 · Tuần 1: đổi bài đọc và bài nghe sang Cambridge 18 Test 4
- Ngày 6 (đọc) = Cambridge 18 Test 4 Passage 2 "The growth mindset" (câu 14–26: chọn đáp án, ghép người A–E, YES/NO/NOT GIVEN). Nối Thinking và Learning của Unit 2 (notion, destiny, perceive, paradoxically, concentrate on, intellectual, deliberate...). Có ghi chú sáu bước đọc từng đoạn và bài "Vận dụng" tóm tắt chuỗi từ khóa đoạn 1–3.
- Ngày 7 (nghe) = Cambridge 18 Test 4 Part 3 "Origami as an educational tool" (câu 21–30). Script lấy từ OCR bản PDF của chủ dự án, bỏ hai câu hướng dẫn của giảng viên. Câu 21 và 22 (chọn hai) tách thành hai câu, mỗi câu loại đáp án đúng còn lại khỏi lựa chọn.
- Urban farming (D9) và khảo sát giao thông (D11) chuyển sang "Bổ trợ" (hợp Tuần 11 và Tuần 4). Không xoá.
- build.py: câu hỏi có thể mang thứ tự lựa chọn cố định (A–E, A–G) ở phần tử cuối của tuple.
- Dữ liệu: scripts/g1/day1213.py (import vào day89.DAYS). Test: tổng 56 bài, Tuần 1 = 8, Bổ trợ = 6.
- Chưa làm: Cam 17 Test 2 Part 4 (thiếu script và đáp án trong file đã gửi); Speaking Cam 21 Test 2 Part 2–3 (app chưa chấm Speaking, trang 53 mới có ảnh).

## 2026-11-13 · Ngày 6: bài giảng đọc chủ động viết tay
- scripts/g1/lecture_d12.py: bài giảng cho phiên đầu của Ngày 6 ("Đọc chủ động · tóm tắt từng đoạn"): hiểu trước làm câu hỏi sau; sáu bước; đọc tiêu đề; đoạn 1–3 của The growth mindset (gạch từ khóa, bỏ chi tiết, gom số liệu, chuỗi mũi tên, ý chính, giá trị); đảo ngược lời chê thành lời khen ở đoạn cuối. Phiên này đứng đầu và gắn với bài "câu của tôi" (tóm tắt chuỗi từ khóa); từ vựng rồi câu hỏi theo sau.
- Frontend: scene mới `para_filter` trong LectureScenes.tsx (từ khóa sáng lên, chi tiết bị gạch, chuỗi mũi tên, ý chính, giá trị); dùng lại ref_table và fix_pairs.
- Slide không nói tên thầy, sách hay trang.

## 2026-11-16 · Gia cố bảo mật (xác thực, phân quyền, header)
- Nội dung bài học (bài luyện, đáp án, slide, trạng thái bài giảng) chỉ trả cho tài khoản đã đăng nhập: `deps.ensure_lesson_open` trả 401 cho khách. Danh sách bài và phần xem trước vẫn công khai. Tạo bản ghi âm MỚI cũng cần access token (`audio._signed_in_or_401`); nghe bản đã có vẫn mở.
- Đăng nhập có giới hạn (Redis): 5 lần sai mỗi tài khoản, 20 mỗi địa chỉ trong 15 phút (`ratelimit.login_check/login_failed`). Redis lỗi thì từ chối đăng nhập (503).
- Chỉ access token gọi được API (`security.decode_access_token`). Refresh token có `jti`, dùng một lần (`ratelimit.refresh_token_unused`); token cũ không có `jti` bị từ chối, nên mọi phiên cũ phải đăng nhập lại một lần.
- Refresh token nằm trong cookie HttpOnly `haru_rt` (SameSite=Strict, Path=/api/v1/auth); ở production không trả trong body. Thêm `POST /auth/logout`. Frontend giữ access token trong bộ nhớ, localStorage chỉ còn cờ `haru.session`.
- JWT dùng PyJWT (bỏ python-jose); nâng python-multipart 0.0.31 (Pillow giữ 11.3.0 vì google-genai 0.3.0 yêu cầu pillow<12); thêm `cryptography` (trước đi kèm jose, google-auth cần).
- Production tắt `/docs` và `/openapi.json`; `CORS_ORIGIN_REGEX` mặc định rỗng.
- Triển khai site: LUÔN dùng `sh deploy/site-deploy.sh <thư mục build>` trên VM. Script sinh khối Caddy của site (`deploy/make_site_caddy.py`) với CSP liệt kê hash các script inline của bản build đó; chép site bằng tay mà không chạy script thì trang trắng. Khối site nằm ở `/opt/haru/mcp/caddy/ielts.caddy`, được `import` từ Caddyfile chính của máy chủ.
- Test: `tests/test_auth_hardening.py` (không cần DB).

## 2026-11-17 · Ngày 3 (bài 46): viết lại hai bài giảng theo chuẩn bài 44
- `scripts/g1/lecture_d3.py` viết lại theo buổi 2 và buổi 3 của thầy. Buổi 1 (13 slide): câu hỏi mua rau (việc đã xong, không nêu lúc nào; không phải "vẫn đang mua"), hai nhánh tách biệt, thắc mắc "không nói thời gian sao có since 2003", `Have you ever been to Italy?` rồi kể bằng quá khứ đơn, since / in / for (for chỉ là giới từ), trạng từ tần suất đi được với hoàn thành, một chỗ trống ba cách chia (have gone / went / are going), ba mẫu, bốn lỗi. Buổi 2 (11 slide): tình huống gọi cả buổi sáng, ba bước kiểm tra, hai câu mẫu trên trục thời gian, quy tắc thay thế, khi hai thì khác nghĩa, lỗi, breath / breathe.
- `days.txt` Ngày 3: thẻ ngữ pháp thêm các ý trên; thêm 5 câu luyện (mua rau, Da Lat, piano đã nghỉ, often + hoàn thành, xem tivi bốn tiếng).
- Frontend: trục thời gian có ba kiểu mới (`done` = đã xong không rõ lúc nào, `point` = một thời điểm nêu được, `trace` = vừa dừng còn dấu vết); bốn hình động mới (`basket`, `piano`, `runner`, `ball`).
- Triển khai site bằng `deploy/site-deploy.sh` (CSP theo hash).
- Thẻ "Trục thời gian" của Ngày 3 giờ là hình vẽ: năm câu hỏi trên một trục (frontend `TimeAxis.tsx`), mỗi dòng ứng với một câu ví dụ của thẻ theo đúng thứ tự (lặp lại, tạm thời, kéo tới bây giờ, đã xong không nêu lúc nào, đã xong nêu được lúc nào). Đổi thứ tự hay số câu ví dụ của thẻ này trong `days.txt` thì hình không hiện nữa (thẻ trở về danh sách ví dụ thường).
- Ngày 3, soát phần thẻ, từ và bài tập (2026-11-17): rút gọn phần chữ của 5 thẻ ngữ pháp, tách ví dụ thành từng câu; mỗi câu ví dụ có trục thời gian nhỏ (frontend `TimeAxis.tsx`, bảng `EXAMPLE_LANES` khớp theo đúng câu tiếng Anh, đổi câu trong `days.txt` thì phải đổi ở đó). Bài "chọn trục thời gian": bốn lựa chọn được vẽ thành trục (`OPTION_LANES`, khớp theo chuỗi lựa chọn trong ngân hàng bài tập). Thẻ từ vựng có hình cho 9 từ của Ngày 3 (`WORD_PICTURE`).

## 2026-11-17 · Hành trình Thiên Nga, Đợt 1

- **Khoảnh khắc theo tài khoản**: cột `journey.seen` (JSONB, migration `d1f6b3a8c2e4`; migration KHÔNG tự chạy, phải `alembic upgrade head` trong container api). `GET /me/plan` trả `journey.seen`; `PUT /api/v1/me/journey/seen` ghi lại (bản có `at` cũ hơn bị bỏ qua). Frontend lấy bản mới hơn giữa tài khoản và localStorage `haru.journey.v1`, chỉ ghi khi có thay đổi.
- **Hiệu năng** (frontend): quạ bay bằng transform (`--sw` = bề rộng cảnh, đo bằng ResizeObserver); cảnh tạm dừng mọi animation khi ra khỏi màn hình hoặc tab ẩn (`data-paused`); thiên nga không đổi khung hình khi tab ẩn; bỏ blur trong `jr-rise`.
- **Ảnh theo kích thước**: bản 960 và 1280 px cho 11 ảnh lâu đài và ảnh hero (`srcSetOf` trong `assets.ts`); `vines-front` giữ nguyên vì bản nhỏ không nhẹ hơn.
- **Tiếng sự kiện**: `src/lib/journey-sound.ts`, tổng hợp bằng Web Audio, không có tệp âm thanh; bật sẵn, có công tắc trong Cài đặt; im khi bài học đang phát tiếng hoặc tab ẩn.
- Chưa làm: các animation một lần (`jr-last-petal`, `jr-petal-up`, `jr-before`, `jr-after`) vẫn dùng left/top/filter.

## 2026-11-17 · Bài 47 (G1 · Ngày 4): Hệ thống bốn thì hiện tại

- Nguồn: buổi 3, chặng 4 (01:06–01:19) của khóa học, cộng các ý cùng buổi: bài thi có một đáp án còn ngoài đời theo ý muốn nói; lặp lại thì không còn tạm thời; `own` cho tài sản lâu dài; câu hỏi dùng thì đơn giản nhất.
- Tiêu đề mới "Hệ thống bốn thì hiện tại"; slug giữ nguyên qua `KEEP_SLUG` trong `scripts/g1/build.py`.
- 5 thẻ: bản đồ hai câu hỏi (4 ô) · đơn hay tiếp diễn · hoàn thành hay hoàn thành tiếp diễn · làm bài và dùng thật · một câu Speaking bốn thì.
- `scripts/g1/lecture_d4.py`: hai bài giảng viết tay, 10 từ theo cặp kèm câu gợi nhớ (`NOTES`), `reshape` chia 3 buổi.
- Bài tập: giữ nguyên I1–I6, Q1–Q4, B1–B4, F1–F6 (cùng id), thêm T1–T4, I7–I9, Q5–Q8, B5–B6, F7, một câu nghe chép, đổi đề M1.
- Frontend: cảnh `tense_grid`, làn `repeat`; thẻ ngữ pháp có hình `TenseMap`; hình `kettle`, `red_sea`; hình cho 10 từ; làn cho các câu ví dụ mới; phương án trục thời gian "vừa dừng, còn dấu vết".
- `tests/test_lesson47_quality.py`. Còn hỏng: `test_a_sitting_is_not_too_heavy` (Ngày 1 có 4 thẻ một buổi, chờ chủ dự án quyết).
- Audio bài giảng tự tạo lại ở lần mở đầu tiên.

## 2026-11-17 · Thẻ ngữ pháp: khối hình thay đoạn chữ

- `Rich.tsx` (frontend) có thêm ba khối, viết ngay trong `use:` của thẻ:
  - `fork: câu hỏi | Không | kết quả | Có | kết quả`: ngã rẽ, chạm một nhánh để làm nổi nhánh đó.
  - `step: bước | chi tiết`: các dòng liền nhau thành các bước đánh số; chi tiết là tiếng Anh thì chạm để nghe.
  - `side: nhãn | câu | chú thích | shape`: các dòng liền nhau xếp cạnh nhau để so sánh. `shape` vẽ trục thời gian nhỏ (`span`, `done`, `point`, `trace`, `window`, `repeat`, `always`, `ended`); câu tiếng Anh chạm để nghe. Hai nhóm `side` liền nhau phải tách bằng một dòng `!` hoặc `##`.
- Đã viết lại 10 thẻ của Ngày 3–4 bằng các khối này cùng `pat:`, `prep:`, `tl:`, `chips:`.

## 2026-11-17 · Bỏ trích nguồn khỏi nội dung người học thấy

- Quy tắc: tên sách, số trang, dòng "Nguồn" chỉ để trong `source` và `editor_notes` (không hiển thị). Mọi trường người học thấy (tiêu đề, tóm tắt, thẻ, bài giảng, lời giải thích) không nêu sách hay trang.
- `scripts/g1/build.py` không còn gắn `[sách · bài (trang)]` sau lời giải thích; `pack_title` không ghi tên sách. Các bài đổi tiêu đề giữ slug cũ qua `slug_title`.
- Còn lại, chờ chủ dự án quyết: lộ trình B1 (dòng "📖 Trong sách: Unit …, trang …" trong ghi chú của 42 bài, chủ đề "Destination B1 · Lấy gốc", trang tổng quan, trang giới thiệu).
- Kiểm thử cũ đếm "42 bài" (test_dictation, test_feathers, test_mistake_book, test_progress) đã lỗi thời từ khi có G1, cần cập nhật.

## Tuần 2 · Ngày 1 — Quá khứ đơn (g1-d21), đã soát và deploy

- Nguồn: `scripts/g1/days.txt` (`#D 21`), bài giảng `scripts/g1/lecture_w2d1.py`, kiểm thử `tests/test_lesson_w2d1_quality.py`. Kế hoạch tuần: `docs/WEEK2_PLAN.md`.
- `build.py` hỗ trợ tuần: `WEEK`, `DAYNO`, `TOPIC_BY_WEEK`, `BOOK_BY_WEEK`, `EDITOR_BY_WEEK`; nhãn bài tập "Tuần 2 · Ngày 1". Câu Q không có "( )" là câu hỏi về ngôn ngữ: tiêu đề "Chọn đáp án", hướng dẫn "Chọn phương án đúng."
- Agent cấp cao đã soát hai vòng (22 điểm, rồi kiểm lại). Đã sửa: quy tắc gấp đôi phụ âm; The last time và since không còn nói tuyệt đối; lời giảng gọi âm đuôi -ed bằng từ ví dụ (worked, played, wanted) để giọng đọc không đánh vần chữ cái; câu tiếng Anh luôn tách dòng riêng khỏi lời tiếng Việt; buổi 2 tối đa 7 câu, phần dư mở đầu buổi 3; nhãn bảng ngắn cho màn 375 px; hình improve/prototype/engine/design thay mới.
- Quy tắc viết lời giảng rút ra: không để chữ cái Latin đứng lẻ (t, d, e d, id) trong câu tiếng Việt; câu tiếng Anh trong lời giảng là dòng `en` riêng.
- Chưa làm: xem trực quan trên tài khoản đăng nhập; hình improve (cột tăng) cần so cạnh develop (biểu đồ đi lên) trên màn hẹp.
- Kiểm thử còn lỗi đã biết: `test_a_sitting_is_not_too_heavy` (Tuần 1 Ngày 1 có 4 thẻ), chờ chủ dự án quyết.
- Tiếp theo: Ngày 2 — quá khứ tiếp diễn (bài A, B của Unit 3).
- Sự cố 25/11: `site-deploy.sh` chép Caddyfile của Haru Korean (không có dòng import) làm cấu hình chính, nên lần reload làm mất site IELTS khoảng 1 phút (lỗi TLS). Đã khôi phục; script nay tự thêm `import /run/haru-mcp/caddy/ielts.caddy` và dừng nếu thiếu. Kiểm tra sau deploy từ VM: `curl https://ielts.34-9-216-231.sslip.io/` phải trả 200.

## Tuần 2 · Ngày 2 — Quá khứ tiếp diễn (g1-d22), đã soát và deploy

- Nguồn: `scripts/g1/days.txt` (`#D 22`), bài giảng `scripts/g1/lecture_w2d2.py`, bài sách A và B trong `scripts/g1/book_items.py` (mã `W2A`, `W2B`, ngày 22; đáp án của sách, lời giải theo Buổi 3 chặng 4–5, có phân biệt "đáp án bài thi" và "ngoài đời"), kiểm thử `tests/test_lesson_w2d2_quality.py`.
- Sáu thẻ: công thức và đuôi -ing; một điểm hay một khoảng; when và while; than phiền và dựng cảnh; khi nào không dùng tiếp diễn; hỏi và kể. Mười từ: crash, freeze, install, download, connect, battery, screen, signal, software, update (Oxford BrE).
- `reshape` chọn câu hỏi xoay vòng theo thẻ (mỗi thẻ được dạy có ít nhất một câu), tối đa 7 câu một buổi; phần dư mở đầu buổi 3. Hai buổi "Luyện theo sách" (22 câu) xếp cuối ngày.
- Giao diện: ba hình trục mới `pwin` (khoảng quanh một mốc), `cut` (bị cắt ngang, chuỗi lựa chọn `━━ϟ┄┄`), `pair` (song song) trong TimeAxis, Rich (`side:`) và LectureScenes; LectureScenes có thêm `two` (hai việc rời nhau). Hình mới: crash, frozen, install, download, plug, battery, monitor, signal, code_window, refresh, rain, bulb_off.
- Soát hai vòng bởi agent cấp cao: đã sửa Q5 và F4 (từng có hai đáp án), trap thẻ 2 tự mâu thuẫn, quy tắc gấp đôi phụ âm khi đọc (cả Ngày 1), tách câu tiếng Anh khỏi lời tiếng Việt, bỏ gạch những câu vẫn đúng trong ngữ cảnh khác.
- Quy tắc rút ra: phương án nhiễu và câu bị gạch phải sai trong mọi ngữ cảnh, hoặc lời giải phải nói rõ "đáp án bài thi".
- Chưa làm: xem trực quan trên tài khoản đăng nhập.
- Tiếp theo: Ngày 3 — quá khứ hoàn thành và quá khứ hoàn thành tiếp diễn (bài C, D của Unit 3).

## Tuần 2 · Ngày 3 — Quá khứ hoàn thành và quá khứ hoàn thành tiếp diễn (g1-d23), đã soát và deploy

- Nguồn: `scripts/g1/days.txt` (`#D 23`), bài giảng `scripts/g1/lecture_w2d3.py`, bài sách trong `scripts/g1/book_items.py` (`W3C` lá thư 16 chỗ, mỗi câu hiện các chỗ chưa làm dưới dạng "(a / b)"; `W3D` 10 câu), kiểm thử `tests/test_lesson_w2d3_quality.py`. Đáp án đối chiếu bảng đáp án của sách (OCR trang khóa) và Buổi 3 chặng 5–6.
- Năm thẻ: công thức và nghĩa "xảy ra trước"; quy tắc bối cảnh (hội thoại Jim, câu cuối có earlier); không lạm dụng had và mẫu It was the first time; dạng tiếp diễn (thời lượng, dấu vết); chọn dạng đơn hay tiếp diễn. Mười từ: launch, save, fail, fix, delete, bug, version, backup, feature, file. (save thay test vì test đã là từ Tuần 1, khóa WORD_PICTURE theo headword.)
- Giao diện: hình trục `before`, `upto`, `ptrace` (cùng ký hiệu ghim mốc quá khứ) trong TimeAxis, Rich, LectureScenes; LectureScenes thêm `pointat` (việc xảy ra đúng mốc). Mười hình từ mới.
- Soát hai vòng: sửa tip collocation (have ready vẫn có), F2 từng có hai đáp án, ghi "đáp án bài thi" cho C1, C9, D3, F3, F4 và nhận cả dạng còn lại; không đọc "V3" trong lời giảng (nói "quá khứ phân từ"); tên Nga đổi thành Anna cho giọng Anh.
- Quy tắc rút ra: câu ví dụ và câu xếp có had + V3 cũng phải có mốc quá khứ đơn; khi lời giải nói một dạng khác "cũng đúng" thì ô đáp án phải nhận dạng đó.
- Chưa làm: xem trực quan trên tài khoản đăng nhập. Ghi chú cho Ngày 4: hình `upto` và `ended` gần giống nhau, cần xem lại khi đặt tám thì cạnh nhau.
- Tiếp theo: Ngày 4 — hệ thống tám thì và quy trình ba bước chọn thì quá khứ.

## Tuần 2 · Ngày 4 — Hệ thống tám thì và ba bước chọn thì quá khứ (g1-d24), đã soát và deploy

- Nguồn: `scripts/g1/days.txt` (`#D 24`), bài giảng `scripts/g1/lecture_w2d4.py`, bài sách E trong `scripts/g1/book_items.py` (`W4E`, 8 câu, đáp án sách; trên lớp không chữa nên lời giải do khóa học viết theo ba bước), kiểm thử `tests/test_lesson_w2d4_quality.py`.
- Năm thẻ: bản đồ tám thì từ ba câu hỏi (thêm "nhìn từ bây giờ hay từ một mốc quá khứ"; lùi động từ chia đầu tiên; quá khứ đơn là thì mặc định cho việc đã xảy ra); cặp hiện tại và quá khứ; ba bước; đáp án bài thi và ý muốn nói; câu chuyện Part 2 bằng bốn thì quá khứ. Mười từ: share, store, access, upload, browse, account, password, storage, user, privacy. Không dạy used to, would (trên lớp không giảng).
- Buổi 1 dạy thẻ 1–2, buổi 2 dạy thẻ 3–5 (ba bước mở đầu buổi 2), mỗi buổi 7 câu hỏi.
- Giao diện: `EightMap` trong `TimeAxis.tsx` (bản đồ bốn ô của Tuần 1 có nút "Nhìn từ bây giờ / Từ một mốc quá khứ"), gọi từ `GrammarCards.tsx` khi thẻ bắt đầu bằng "Tám thì · bản đồ" và có đúng 8 ví dụ. Bài giảng dùng hai cảnh `tense_grid` (hiện tại rồi quá khứ). Mười hình từ mới.
- Soát hai vòng: sửa cách nói "lùi trợ động từ đầu tiên" (sai với quá khứ đơn và với was là động từ chính), ví dụ của user (had gained), câu had thiếu mốc, F3 nhận lived, bỏ danh sách "dấu hiệu nhận biết" để giữ đúng lời thầy (đi qua ba bước với cả câu), RUBRIC Speaking ghi Fluency and coherence (cả Ngày 1–4).
- Quy tắc rút ra: câu xếp chỉ nhận một thứ tự, nên câu tiếng Việt phải đi theo thứ tự câu tiếng Anh; tối đa 10 từ.
- Chưa làm: xem trực quan trên tài khoản đăng nhập.
- Tiếp theo: Ngày 5 — từ vựng C1 Unit 4 (30 từ cốt lõi, Buổi 4 chặng 1–3).

## Rà soát bài giảng Tuần 2 (25/11)

- Đã rà soát cả 8 buổi của Ngày 1–4 (`scripts/g1/lecture_w2d{1..4}.py`) theo cách dạy của thầy: mở bằng câu chuyện, hỏi trước khi nêu quy tắc, công thức đặt trước, slide ít chữ.
  - Tách các câu narration dài.
  - Mỗi recap mở đầu bằng quy tắc một dòng của ngày đó.
  - Sửa các quy tắc bị nói quá: had + V3 vẫn dùng được với mốc giờ; had không bắt buộc đi kèm before/after.
  - Thêm ví dụ còn thiếu: chuyến xe buýt (QKTD), "By 2010…", lá thư, hai câu Anna (had run / had been running), bẫy "đang".
- Thêm ba cảnh mới trong `LectureScenes.tsx`:
  - `chat_dialogue`: hội thoại có đánh dấu anchor, before và wrong.
  - `story_strip`: khung truyện tranh hoặc lá thư.
  - `decision_flow`: ba bước chọn thì, có ví dụ chạy thử.
  - TenseTimeline và SpeakingAnswer chỉ hiện nghĩa tiếng Việt của dòng đang đọc.
- Đo ở khổ 390 px: không có slide nào tràn ngang. Hầu hết slide cao 640 px; slide Speaking của buổi 3-2 và 4-2 cao khoảng 710–740 px.
- Test an toàn: 289 passed. Còn 1 lỗi có từ trước: `test_a_sitting_is_not_too_heavy` (Tuần 1 Ngày 1, buổi có 4 thẻ), đang chờ người dùng quyết định.
- Đã triển khai: api và worker (seed g1-d21..24 = updated), site (CSP khớp, cả IELTS và Korean đều trả 200).
- Audio: chỉ được thu khi học viên bấm phát lần đầu (mỗi buổi một bản). Tuần 2 chưa có bản nào nên chưa nghe kiểm tra được. Thu trước sẽ tốn TTS.
- Tiếp theo: Tuần 2 Ngày 5 (từ vựng C1 Unit 4).

## Tuần 2 · Ngày 5 — Thay đổi và công nghệ (g1-d25), đã soát và deploy

- Nguồn: `scripts/g1/day25.py` (danh sách từ, 5 buổi; bài A–D kèm đáp án sách, trang 284), bài giảng `scripts/g1/lecture_w2d5.py` (5 bài giảng viết tay, PRON Oxford BrE, NOTES), kiểm thử `tests/test_lesson_w2d5_quality.py`. Dựng bằng `vocab_day()`: build day 25, `VOCAB_W2 = {25: W2D5}` trong `build.py`, `DAYS[25]` trong `days56.py`, SECTIONS nối vào `book_items.py`. sort_order 125.
- 30 từ cốt lõi theo bộ lọc Buổi 4, chia 5 buổi:
  - kéo dài, giữ: endure, last, maintain, remain, sustain, persist;
  - thay đổi: shift, modify, transform, reform, adjust, distort;
  - đi lên, đi xuống, thay thế: evolve, progress, mature, deteriorate, decay, substitute, switch;
  - xã hội: uniform, conservative, radical, dynamic, novel, influence, innovation, potential;
  - công nghệ: primitive, technique, resource.
  - Thêm 5 từ chỉ cần nhận ra (priority recognize): breakthrough, network, data, console, craft.
- Sau 5 buổi giảng là các buổi: Tiếp nhận (B + D, 22 câu chọn), Vận dụng (Câu của tôi), Rèn luyện (A 10 câu gõ, C 16 câu gõ).
- Cảnh trong bài giảng: picture_cards, fix_pairs, ref_table, story_strip (nước Anh sau chiến tranh). 19 hình từ mới trong `StoryArtWords.tsx` (oak, calm_face, shift_arrow, butterfly, slider, warp_mirror, evolve_steps, sprout_tree, cloud_down, leaf_decay, sub_board, same_houses, anchor, root, seed, stone_tool, drop, gamepad, chisel).
- Soát cấp cao, đã sửa:
  - Câu B2 và B6 lộ đáp án của câu 3 và 7.
  - Lời giải B12, C1 (It's time + V-ed học ở Tuần 10), C9 (đọc cả hai cách), C10 (tiếng Anh Mỹ có an alternate route), A2, A7, B11, C5, C7.
  - endure + tân ngữ là nghĩa "chịu đựng".
  - Câu "Sau a real" trong lời giảng.
  - slug bỏ "C1 and C2".
- Sửa kèm: tiêu đề bài "Câu của tôi" của các ngày từ vựng dùng số ngày người học thấy (trước ghi "Ngày 7" cho Tuần 1 Ngày 5; các bài Bổ trợ ghi "Bổ trợ").
- Kiểm tra:
  - Bản xem trước 390 px: 55 slide, đều cao 640 px, không slide nào tràn.
  - Bộ test đầy đủ có 31 lỗi, giống hệt bản trước thay đổi (test_dictation, test_progress, test_feathers, test_mistake_book, test_lesson_sessions…), không có lỗi mới.
  - Test của ngày: 80 passed.
- Audio chưa thu (thu khi học viên bấm phát lần đầu).
- Tiếp theo: Tuần 2 Ngày 6 — đọc chậm The steam car (Cam 18 Test 3 Passage 2).

### Đối chiếu lại với ghi chú chi tiết Buổi 4 (25/11, tối)

- Nguồn đối chiếu: bản ghi chú chi tiết Buổi 4 người dùng đã tải lên (`ghi_chu_chi_tiet_buoi_4_vocab_c1_reading_cam18_thay_minh.md`, chặng 1–3 và phần tổng kết).
- Danh sách từ: đúng 30 mục thầy lọc trên lớp.
  - Ba mục học nguyên cụm: make progress, have an influence on, natural resource.
  - Bỏ 5 từ "nhận ra" tự thêm trước đó (breakthrough, network, data, console, craft). Các từ này chỉ còn trong bài D; console và data có ở cảnh luyện phát âm.
- Thêm cách giảng của thầy:
  - Ba bước học từ: lọc động từ và danh từ; mười từ mỗi ngày, nhẩm (rehearsal) cho trí nhớ ngắn hạn; hiểu khái niệm, từ loại, giới từ, cụm và gặp lại 10–15 lần cho trí nhớ dài hạn. Kèm hai lời khuyên: không có đường tắt, và lên trình độ cao thì chuyển sang từ điển giải nghĩa bằng tiếng Anh.
  - Cảnh "một chữ tiếng Việt, năm từ tiếng Anh" (change, shift, modify, substitute, switch). substitute giảng theo mô hình "cái mới đè vào chỗ cái cũ".
  - modify bằng hình ảnh độ xe ô tô.
  - uniform society bằng ví dụ xã hội Việt Nam.
  - evolve: từ sinh vật sang xã hội.
  - maintain là ngoại động từ (a balance, my grades, a car); remain là nội động từ, động từ nối.
  - persist dịch theo sắc thái: cố chấp hay kiên trì.
  - Manh mối trong câu: fixed → dynamic, New and → innovative.
  - Ba cách loại đáp án: thời gian, giới từ, phạm vi kết hợp.
  - Lỗi từ loại: danh từ sau will; technical sau a.
  - Phát âm: console, data, technique/technical, experience, substitute, mature.
  - Lời khuyên tra hình ảnh cho đồ vật và công nghệ.
  - Câu chuyện nước Anh có thêm revolution, status quo và mẫu away from … towards ….
- Bài C bổ sung câu 16 (The political situation … has deteriorated rapidly), theo đáp án sách và lời chữa trên lớp. Bản OCR trước đó thiếu câu này.
- Lời giải sửa theo lời thầy: A1, A2, A5, A7, B12, C11, D6, D7.
- Soát cấp cao lần hai dựa trên ghi chú; đã sửa hết các mục bắt buộc.
- Bộ test đầy đủ vẫn có đúng 31 lỗi cũ như trước thay đổi; các test của ngày đều đạt.

## Tuần 2 · Ngày 1–4: đối chiếu lại với ghi chú chi tiết Buổi 3 (25/11, tối)

- Nguồn: `ghi_chu_chi_tiet_buoi_3_past_tenses_thay_minh.md` (bản người dùng tải lên), cả 6 chặng và phần tổng kết. Soát từng thẻ, từng lời giảng, từng lời giải bài A–D/E. Sau đó một tác tử cấp cao đối chiếu độc lập; đã sửa hết các mục bắt buộc.
- Kết quả chung: nội dung, ví dụ và đáp án bám sát lớp. Đáp án A (12), B (10), C (16), D (10) đều khớp với đáp án thầy chốt.
- Đã bổ sung:
  - **Ngày 4:** phần ôn bốn thì hiện tại bằng câu mẫu, như thầy làm ở chặng 4.
    - Hiện tại đơn: sự thật chủ quan, kể cả khi nói dối giờ thức dậy.
    - Hiện tại tiếp diễn: tạm thời, than phiền, kế hoạch.
    - Hiện tại hoàn thành: hai nhánh.
    - Hiện tại hoàn thành tiếp diễn: hai nhánh, với hai câu mẫu của thầy.
    - Kèm lời khuyên "nhớ câu mẫu, suy ra cách dùng".
  - **Ngày 2:**
    - Hình ảnh điểm/khoảng bằng sự kiện lịch sử, viết trung tính theo mục 3 của kế hoạch: The war ended in 1975 / In 1974, the two sides were still fighting.
    - Câu Mr Connors owned two houses kèm câu đùa, ghi rõ là để dễ nhớ.
  - **Ngày 3:**
    - get ready / không có have ready.
    - Cụm have/get lessons (trước ghi take lessons).
    - Lá thư đổi thành Dear Lisa, đúng như sách.
  - **Lời giải bài tập** ghi rõ "đáp án bài thi" ở những câu thầy nói ngoài đời vẫn dùng dạng kia: A1, A3, A4, A5, A7, A9, A10, B5, B10, D4, cùng các câu I/Q tương tự.
  - **Đáp án gõ mở rộng** theo lời thầy: D8 nhận hadn't had; D10 nhận had listened và was listening.
- Lời giảng không còn cụm tiếng Anh từ 3 từ (the last time, it's the first time, had been late) và không còn chữ cái Latin đứng riêng (điểm B, âm i, ngôi I…).
- Ghi thêm mục 16 vào WEEK2_PLAN: đoạn kể phối hợp được rút gọn.
- Kiểm tra:
  - Bộ test đầy đủ vẫn đúng 31 lỗi cũ; test của Tuần 2 đều đạt.
  - Bản xem trước 85 slide không tràn. Hai slide Speaking (3-2, 4-2) vẫn hơi cao như trước.
  - Đã cập nhật api/worker: g1-d21..24 = updated.

## Tuần 2 · Ngày 6 — Đọc chậm The steam car (g1-d26), đã soát và deploy

- Nguồn:
  - `scripts/g1/day26.py`: bài đọc (PARAS A–G, lấy từ OCR trang 66–67 và đã đối chiếu ảnh), câu 14–23, tóm tắt 24–26 (SECTIONS W6S, gõ), từ vựng, hai bài "chuỗi từ khóa".
  - `scripts/g1/lecture_w2d6.py`: bốn bài giảng viết tay, PRON Oxford BrE, NOTES, `reshape()` cho hai buổi từ, `finish()` sắp thứ tự buổi.
  - `tests/test_lesson_w2d6_quality.py`: 31 test.
- Cách dựng:
  - Dựng bằng `vocab_day()`: build day 26, `VOCAB_W2[26] = W2D6`, `DAYS[26]` trong `days56.py`, SECTIONS nối vào `book_items.py`.
  - `build.py` gọi `W2D6.finish(sessions, bank)`. Hàm này đổi khung và checklist của hai bài viết sang việc viết chuỗi từ khóa.
  - sort_order 126; test seed lên 62 bài, Tuần 2 = 6.
- Thứ tự buổi (hiểu trọn bài trước, câu hỏi để cuối):
  1. Đọc chủ động: rà bài và tóm tắt đoạn A, B. Cuối buổi người học tự viết chuỗi cho C, D.
  2. Buổi từ 1: inherit, shortcoming, phase out, rekindle, prototype, comprise, feat, accelerate. Có cảnh gặp lại từ Ngày 5 trong bài.
  3. Buổi từ 2: investment, enhancement, deposit, glitch, viable, emission, fold, maintenance. Có cảnh họ từ động từ → danh từ.
  4. Đọc chủ động: câu dài và mạch thông tin. Cuối buổi người học tự viết chuỗi cho E, G và một câu tóm cả bài.
  5. Câu 14–20 (tiêu đề đoạn).
  6. Câu 21–23 (trắc nghiệm).
  7. Rèn luyện: câu 24–26 (gõ).
- Phương pháp theo Buổi 4, chặng 4–6, dạy trên bài này:
  - Tự rà bài 4 bước, đọc lại trong 7 phút.
  - Tiêu đề và phụ đề.
  - para_filter cho đoạn A, B, F: tô từ khóa, gạch chi tiết, chuỗi, ý chính, giá trị.
  - Từ chuyên ngành (boilers, hand-crank starters, pistons, kerosene): gợi ý ngay trong câu hoặc phần ngay sau, kèm lời khuyên tra bằng hình ảnh.
  - Lướt qua tính từ và trạng từ lạ.
  - "Tiêu đề là bản tóm tắt tốt nhất của cả đoạn".
  - Mệnh đề rút gọn, giải thích bằng câu Harry Potter.
  - Gạt phần chèn sang một bên.
  - Cụm danh từ đọc từ danh từ chính.
  - Trục thời gian và các thì (story_strip, nối với Ngày 1–4; có bước quay ngược 1906 sau 1912).
  - Những cụm chỉ ngược về trước.
  - Nghĩa bóng.
  - Ngữ pháp khó hay ngữ pháp hiệu quả.
  - Làm câu hỏi bằng việc hiểu bài, chưa cần mẹo.
- Câu hỏi:
  - Đáp án theo sách (trang 124): 14 iii, 15 viii, 16 vi, 17 v, 18 vii, 19 i, 20 iv, 21 A, 22 C, 23 B, 24 speed, 25 fifty/50, 26 strict.
  - Schema chỉ cho tối đa 5 lựa chọn, nên mỗi đoạn cho 5 trong 8 tiêu đề, giữ số La Mã của sách. Đoạn G không cho tiêu đề ii, vì câu "never a financial success" dễ đọc thành ii.
  - Mọi lời giải đều tóm tắt đoạn trước rồi mới so tiêu đề.
- Không thêm hình mới. Mười lăm từ dùng hình có sẵn qua WORD_PICTURE (prototype đã có hình "model").
- Soát cấp cao: không có đáp án sai. Đã sửa:
  - Lời giải câu 19, 22, 23, 24.
  - Trên trục thời gian: "tháng Tư năm sau"; had received là chủ động.
  - Gợi ý cho từ chuyên ngành nằm ngay trong câu, không phải câu sau.
  - Ví dụ trạng từ đổi sang Astonishingly (manually mang ý chính).
  - Ví dụ "ngữ pháp khó": dùng câu có chủ ngữ và động từ bị tách xa.
  - prototype không phải "mẫu thử đầu tiên".
  - Trích dẫn rút ngắn, và trích đúng nguyên văn.
  - Quy tắc which + be chỉ dùng cho V3; với V-ing là which + động từ chia thì.
  - Một số câu chữ khác.
- Kiểm tra:
  - Bản xem trước 390 px: 43 slide, không slide nào cao quá 700 px hay tràn ngang. Ba slide para_filter nhiều chữ vì chứa nguyên đoạn văn.
  - Bộ test đầy đủ vẫn đúng 31 lỗi cũ.
  - api/worker: g1-d26-the-steam-car=created.
  - Đã deploy frontend; hai site đều trả về 200.
  - CSP: make_site_caddy băm script stream sau khi đổi NUL thành U+FFFD, nên một script băm thẳng sẽ ra khác. Điều đó là đúng.
- Audio chưa thu.
- Tiếp theo: Tuần 2 Ngày 7 — nghe The Luddites (Cam 18 Test 3 Part 3, câu 21–30).

### Ngày 6: soát lại audio và slide (25/11, đêm)

- Cách soát: tải bản ghi của 4 buổi về. Gemini chép lại audio theo từng đoạn 76 giây (gemini-3.8-flash, script `/tmp/aud/trchunk.py` trên VM), rồi đối chiếu từng câu với kịch bản. Chỗ nghi vấn được chép lại hai lần cho chắc, kèm đo khoảng lặng bằng ffmpeg silencedetect. Slide được soát bằng bản xem trước 390 px: đọc chữ hiển thị của từng slide, kiểm tra chữ bị cắt, chồng chữ và icon.
- **Lỗi hệ thống của giọng tiếng Việt (Chirp HD):** câu nhiều mệnh đề có dấu phẩy ngay trước "và" thì giọng đọc thường nói ra một tràng âm vô nghĩa. Đo lại trực tiếp:
  - Hai câu có ", và": 7/8 lần bị lỗi, mỗi lần dài 14–23 giây thay vì 6 giây.
  - Cùng hai câu, bỏ dấu phẩy: 0/4 lần lỗi.
  - Vị trí lỗi trong Ngày 6: buổi 1 lúc 1:27 ("phát triển thành, và"); buổi 1 khi ghi lại ("đổi cách gọi, và"); cuối buổi 3; buổi 4 ("tên câu lạc bộ, và" bị chèn thêm chữ "York").
  - Đã bỏ hết ", và" trong lời giảng Ngày 6 và thêm test gate `test_gate_no_comma_before_va_in_spoken_vietnamese`.
  - Lời giảng các ngày khác còn khoảng 120 chỗ ", và" (lecture_d1…w2d5). Script dò `/tmp/aud/detect.py` quét 54 bản ghi đã có (đoạn tiếng Việt dài bất thường so với số chữ). Không thấy lỗi lớn ở các bài tpl-v4 khác. Bài 1 bản tpl-v2 cũ có vài đoạn dài bất thường.
  - Đề xuất, chưa làm: sửa ở engine, bỏ dấu phẩy trước "và" khi gửi câu tiếng Việt cho Chirp, và đọc lại nếu một câu dài bất thường.
- **Lỗi khác đã sửa:**
  - "ga-lông" bị tách thành "ga-l" (giọng Anh đọc) + "ông". Đổi thành "đơn vị nhiên liệu".
  - Bớt các từ tiếng Anh lẻ chen giữa câu: which, was, ing, tain, consist of, comprise.
  - "nên là tính từ" bị đọc thành "tin là". Đổi câu.
  - Câu dẫn của inherit lặp từ hai lần.
  - Tiêu đề hai buổi từ đổi thành "Từ của bài · nửa đầu / nửa sau câu chuyện" (trước là "buổi 2: Buổi từ 1").
  - Thứ tự câu dẫn của glitch.
- Đã ghi lại cả 4 buổi qua `request_lesson_podcast` chạy trong container api (`/tmp/regen.py`, bỏ qua bước đăng nhập), rồi chép lại toàn bộ để kiểm: không còn đoạn vô nghĩa. Các chỗ "cut-off" còn lại đều nằm ở ranh giới giữa hai đoạn chép.
- Slide: 43 slide, không chữ bị cắt, không chồng chữ (các cảnh báo ở para_filter là do khung của chữ trên nhiều dòng), đủ icon. Nhãn chữ hoa 10 px theo thiết kế chung.

## Giọng đọc bài giảng: chặn lỗi ", và" và đọc lại câu dài bất thường (26/11)

- `app/services/tts.py`, trong `_lecture_request` (chỉ áp dụng cho giọng tiếng Việt Chirp):
  - `vi_speakable()` bỏ dấu phẩy ngay trước "và" trong câu gửi cho giọng đọc. Kịch bản và slide giữ nguyên.
  - `vi_take_too_long()`: lần đọc nào dài hơn (1 s + số ký tự / 10) / tốc độ đọc thì đọc lại, tối đa 3 lần, rồi giữ lần ngắn nhất. Câu dưới 15 ký tự không kiểm, vì Chirp tự chèn khoảng lặng vào câu ngắn.
  - Giọng tiếng Anh (Azure) không đổi.
  - Cache key và spec không đổi: bản đã ghi giữ nguyên, bản ghi mới tự dùng engine đã sửa.
- Test: `tests/test_tts_vi_guard.py`. Bộ test đầy đủ vẫn đúng 31 lỗi cũ.
- Thử trực tiếp trên worker với hai câu từng lỗi, mỗi câu đọc 3 lần: 6,1–8,6 giây, đều bình thường (trước khi sửa là 13–23 giây, đọc ra âm vô nghĩa).
- Kiểm tra bản ghi đã có của Tuần 1–2 (21 buổi: entry test, Ngày 1, 2, 7, 12 của Tuần 1 và Ngày 6 của Tuần 2; Tuần 2 Ngày 1–5 chưa ghi):
  - Gemini nghe lại 34 chỗ có ", và" hoặc dài bất thường, so với câu đúng (`/tmp/aud/verify.py` trên VM).
  - Kết quả: 34/34 đúng, không cần ghi lại buổi nào.
  - Để chắc bộ kiểm hoạt động, đã cho nó nghe lại một bản lỗi cũ của Ngày 6: nó báo MISMATCH đúng chỗ.

## Tuần 2 · Ngày 7 — Nghe kỹ The Luddites (g1-d27), đã soát và deploy

- Nguồn:
  - `scripts/g1/day27.py`: lời thoại 26 lượt, đúng script sách trang 111–112, kèm bản dịch; 10 câu hỏi; từ vựng; bài viết.
  - `scripts/g1/lecture_w2d7.py`: bốn bài giảng viết tay, PRON Oxford BrE, NOTES, `reshape()`, `finish()`.
  - `tests/test_lesson_w2d7_quality.py`: 38 test. Có thêm gate chặn một âm tiết tiếng Việt không dấu bị giọng Anh đọc: "lý do," từng bị đọc thành tiếng Anh "do".
- Cách dựng:
  - Dựng bằng `vocab_day()` (build day 27, `VOCAB_W2[27]`, `DAYS[27]` trong days56), sort_order 127.
  - Test seed: 63 bài, Tuần 2 = 7.
  - Một buổi học phải có câu hỏi riêng, nên bài giảng chuẩn bị đi kèm luôn bài nghe.
- Thứ tự buổi:
  1. Từ để nghe trước (1): automation, textile, threaten, repetitive, leisure, unemployment, retire.
  2. Từ để nghe trước (2): productivity, qualification, census (chỉ cần nhận ra), lifespan, redundant; cảnh họ từ.
  3. "Nghe chủ động · chuẩn bị rồi nghe bài": chuyện người Luddite (1811–1816; máy móc thay thợ thủ công từ cuối thế kỷ 18); đọc câu hỏi trước và đoán cách nói lại; nghe thái độ (đồng ý, nghi ngờ, thông cảm); mốc thời gian của nhận xét (hiện tại hoàn thành hay dự đoán); bẫy "You'd expect … but actually" và "I thought … In fact". Rồi làm bài nghe `G1D27L1`.
  4. "Nghe lại · đối chiếu đáp án": đọc to câu đúng, lựa chọn dễ nhầm chỉ nhắc ngắn bằng tiếng Việt (để không nhiễu); bảng diễn đạt tương đương cho câu 21–24 và 25–30; ba lựa chọn dễ nhầm. Rồi bài viết `G1D27M1`.
- Câu hỏi:
  - Đáp án sách (trang 123): 21&22 A, E; 23&24 B, D; 25 G, 26 E, 27 B, 28 C, 29 F, 30 A.
  - Câu 21/22 và 23/24 tách như Tuần 1 Ngày 7.
  - Câu 25–30: mỗi nghề cho năm trong bảy nhận xét, giữ chữ cái sách. Bỏ C ở câu 30 và G ở câu 26 vì có thể tranh luận.
- Soát cấp cao: không có đáp án sai. Đã sửa:
  - Bài giảng trước khi nghe không còn lộ đáp án: ví dụ từ vựng, dự đoán cách nói lại, câu thái độ, ví dụ bẫy và dải tranh đều dùng câu khác với bài.
  - Mốc lịch sử.
  - Lời giải câu 23, 24, 26, 30.
  - Sáu bản dịch lượt thoại.
  - Bài mẫu.
- Hình từ: 12 mục WORD_PICTURE (frontend), dùng icon có sẵn.
- Kiểm tra:
  - Bộ test đầy đủ vẫn đúng 31 lỗi cũ.
  - Xem trước: 31 slide, không tràn, không cắt chữ, đủ icon.
  - Đã ghi audio cả 4 buổi và chép lại toàn bộ bằng Gemini: không có đoạn vô nghĩa. Một chữ "do" bị giọng Anh đọc đã sửa và ghi lại buổi 4.
  - api/worker: g1-d27=created; frontend đã deploy; hai site trả về 200.
- Audio của bài nghe (26 lượt, hai giọng) sẽ ghi khi học viên mở bài; chưa kiểm.

## Tuần 3 · Ngày 1: Tương lai đơn (build day 31, lesson id 64)

- Nguồn: Buổi 5, chặng 1 (ba cách viết; mọi điều ở tương lai đều là dự đoán; bỏ luật gần/xa và luật "chắc chắn trong đầu";
  quyết định lúc nói) và chặng 5 (bài A câu 1, 4, 6, 8; phát âm restaurant, hundreds of years). Kế hoạch: `docs/WEEK3_PLAN.md`.
- Tệp:
  - `scripts/g1/days.txt` khối `#D 31`: 5 thẻ (ba cách viết; dự đoán will/going to, will trang trọng hơn; hai quy tắc cần bỏ;
    quyết định lúc nói; be + V-ing bây giờ hay tương lai), 10 từ (động từ apply, hire, earn, promote, resign; danh từ career,
    salary, interview, employer, deadline; IPA Oxford BrE), 2 T, 5 I, 8 Q, 5 B, 5 F, 3 D, 1 M.
  - `scripts/g1/book_items.py` mục `F1A`: bài A câu 1, 4, 6, 8, 9, dạng "phần trong «» đúng hay sai". Đáp án sách (trang 232):
    cả năm câu giữ nguyên; câu 8 sách nhận thêm we're going to try / we're trying / to try. Câu 6, 8 có "Đáp án bài thi".
  - `scripts/g1/lecture_w3d1.py`: hai bài giảng viết tay, PRON, NOTES, RUBRIC, `reshape()` (buổi 1 thẻ 1–3 + 5 động từ;
    buổi 2 thẻ 4–5 + 5 danh từ + câu Speaking; buổi 3 vận dụng).
  - `build.py`: DAYNO/WEEK thêm 31 → Tuần 3 Ngày 1; TOPIC/BOOK/EDITOR cho tuần 3; `WEEK2[31] = W3D1` (dùng chung hook).
  - `tests/test_lesson_w3d1_quality.py` (25 test); `tests/test_lesson_seed.py`: 64 bài, "Tuần 3 · Việc làm (Work)": 1.
  - Frontend: WORD_PICTURE cho 10 từ.
- Điểm đã chỉnh theo chuẩn ngữ pháp (soát cấp cao):
  - Quyết định lúc nói: will là cách tự nhiên; going to "nghe như đã định từ trước" (không phải "dài"); I'm turning it off now
    là hiện tại tiếp diễn (đang bắt tay làm). Typed key vẫn nhận cả ba.
  - Dự định dùng going to; "I think I'll…" là đoán về bản thân. "What are your plans" → going to.
  - Ba cách viết: nêu rõ sắc thái riêng; nói một câu rằng nhiều tài liệu chỉ gọi dạng will là tương lai đơn.
  - Q "She's ( ) a new job": bỏ phương án "to start" (be to + V là đúng trong tiếng Anh Anh), thay bằng "going start".
  - F "( ) (you / apply)": nhận thêm "Are you applying".
- Gate giọng đọc mới phát hiện: chữ "hay" giữa hai từ tiếng Anh bị gom vào giọng Anh (dùng "hoặc"); "to" đứng riêng bị gom vào
  giọng Việt; từ có dấu nháy (won't, I'll) trong lời giảng bị gate chữ cái đơn chặn.
- Kiểm tra:
  - Bộ test đầy đủ: đúng 31 lỗi cũ (so `/tmp/f_oldsrc.txt`, không khác).
  - Xem trước 26 slide: không tràn, không chồng chữ; bỏ nhãn "MỐC" khỏi ba hội thoại.
  - Audio: buổi 1 (10:29) và buổi 2 (10:53). Soát 141 đoạn tiếng Việt bằng Gemini: 140 khớp, một chỗ giọng đọc lặp "dùng dùng"
    (buổi 2, 5:06). Đã đổi câu, ghi lại buổi 2, soát lại 71/71 đoạn khớp.
  - api/worker: g1-d31=updated; frontend đã deploy; hai site trả về 200.
- Tiếp theo: Ngày 2 (chỉ dùng will: đề nghị, nhờ vả, Shall/Should/Can; câu hỏi tu từ với going to; bài A câu 3, 5, 7, 10, 11).

## Tuần 3 · Ngày 2: Chỉ dùng will (build day 32, lesson id 65)

- Nguồn: Buổi 5, chặng 2 (đề nghị giúp, nhờ vả, câu hỏi tu từ với going to; mẹ và con dọn nhà; giáo viên hỏi lớp có trật
  tự không), chặng 5 (bài A câu 3, 5, 7) và chặng 6 (câu 10, 11; bốn câu hỏi Shall, Should, Can, Will). Kế hoạch: `docs/WEEK3_PLAN.md`.
- Tệp:
  - `days.txt` khối `#D 32`: 5 thẻ (đề nghị giúp: I'll, Shall I, Can I; nhờ: Will you, Could you, Can you; câu hỏi tu từ
    Are you going to…? khi nhờ, bình thường khi hỏi kế hoạch; rủ, gợi ý, xin phép: Shall we, Should we, Can I, Will you;
    cách đọc I'll, won't, want), 10 từ (arrange, cancel, remind, deliver, sign; schedule, document, request, contract,
    agenda; IPA Oxford BrE), 7 I, 8 Q, 5 B, 5 F, 3 D, 1 M.
  - `book_items.py` mục `F2A`: bài A câu 3, 5, 7, 10, 11. Đáp án sách: 3 I'll; 5 Shall/Can; 7 Will/Would/Could/Can you;
    10 và 11 giữ nguyên. Câu 11 lớp đổi sang Shall we; lời giải ghi "Đáp án bài thi" và nói hai cách hiểu.
  - `lecture_w3d2.py`, `tests/test_lesson_w3d2_quality.py`; `build.py` thêm 32 (Tuần 3 Ngày 2, `WEEK2[32] = W3D2`);
    test seed: 65 bài, Tuần 3 = 2. Frontend: WORD_PICTURE 10 từ.
- Theo các điểm cần chỉnh 2–6: không dạy Will I, Will we để rủ; Are you going to…? hỏi kế hoạch là bình thường; bỏ câu
  "I would certainly see that play" và cặp "Will you leave me now?". Ghi chú: câu 12 trong sách là *Will you go to Jason's
  party next Saturday?* (đã sửa lại trong kế hoạch).
- Soát cấp cao: đã sửa 13 điểm, chủ yếu: F "I ( ) (do) it tonight" thêm `if you like` để chắc là lời đề nghị; F "not forget"
  nhận thêm I'm not going to forget; F "( ) I help you?" nhận May; nghĩa của request là "yêu cầu, lời nhờ" (không dùng
  "đề nghị"); phương án nhiễu "Are we starting the meeting?" thay bằng "Let's we start…"; thẻ nhờ vả thêm Can you.
- Kiểm tra: bộ test đầy đủ vẫn đúng 31 lỗi cũ; xem trước 25 slide sạch; audio buổi 1 (8:06), buổi 2 (9:31), soát 109/109
  đoạn tiếng Việt khớp; g1-d32=created; frontend đã deploy.
- Tiếp theo: Ngày 3 (kế hoạch và lịch hẹn, bằng chứng trước mắt, hiện tại đơn chỉ tương lai và mệnh đề thời gian; bài A câu 2, 12, bài B).

## Tuần 3 · Ngày 3: Kế hoạch đã hẹn, dấu hiệu trước mắt, hiện tại đơn chỉ tương lai (build day 33, lesson id 66)

- Nguồn: Buổi 5, chặng 3 (lịch hẹn và văn hoá đặt lịch: bác sĩ, cắt tóc, nhà hàng; dấu hiệu trước mắt: mây đen, hai bạn đi
  xe máy sắp đâm; hiện tại đơn cho lịch trình và sau when) và Buổi 6, chặng 1 (bài B 1–10, We aren't / We're not).
- Tệp: `days.txt` khối `#D 33` (5 thẻ: việc đã hẹn; dấu hiệu trước mắt; hiện tại đơn cho lịch trình và câu hỏi thông tin;
  mệnh đề thời gian when/as soon as/until + hiện tại; We aren't / We're not), 10 từ (book, confirm, attend, commute,
  negotiate; reservation, conference, overtime, branch, receptionist; IPA Oxford BrE), 6 I, 8 Q, 5 B, 5 F, 3 D, 1 M;
  `book_items.py` mục `F3A` (bài A câu 2, 12) và `F3B` (bài B 1–10, có lựa chọn "Cả hai đều đúng"); `lecture_w3d3.py`;
  `tests/test_lesson_w3d3_quality.py`; `build.py` thêm 33; test seed 66 bài, Tuần 3 = 3; frontend WORD_PICTURE 10 từ.
- Đáp án sách (trang 232): A2 You're going to; A12 Are you going to (go to); B: 1 cả hai; 2 I'm going to do; 3 cả hai;
  4 going to buy; 5 cả hai; 6 cả hai; 7 cả hai; 8 Are they broadcasting; 9 leaves; 10 cả hai. Câu B6, B7, B10 lớp ưu tiên
  một cách (Does, going to, Does): lời giải ghi "Đáp án bài thi: cả hai" rồi nói cách lớp ưu tiên. Ghi chú buổi 6 nói câu
  B2 "cả hai đều đúng", nhưng sách chỉ nhận I'm going to do (dự đoán); app theo sách.
- Soát cấp cao: sửa 10 điểm: ô gõ hỏi giờ mở cửa nhận thêm Will the shop (be) open; ô gõ "đã sắp xếp" nhận will be meeting;
  bỏ phương án nhiễu "The train is leaving at 10.15" khi câu không có according to the timetable; bẫy "You will fall" và
  "will leave" bỏ (vẫn là tiếng Anh tự nhiên); mẹo Writing Task 1 không tự thêm dự đoán; "get to the office"; lời giải B8
  và A12 viết lại.
- Kiểm tra: test đầy đủ đúng 31 lỗi cũ; xem trước 23 slide sạch; audio buổi 1 (6:53), buổi 2 (9:22). Soát 98 đoạn: một chỗ
  giọng đọc chèn âm lạ sau "chia hiện tại đơn," (buổi 2, 1:35); đã bỏ dấu phẩy, ghi lại buổi 2, soát lại 56/56 khớp.
- Tiếp theo: Ngày 4 (sẽ đã, sẽ đang, sẽ đã đang: tương lai hoàn thành, tiếp diễn, hoàn thành tiếp diễn; by chứ không phải in;
  vị trí probably; bài C, D).

## Tuần 3 · Ngày 4: Sẽ đã, sẽ đang, sẽ đã đang (build day 34, lesson id 67)

- Nguồn: Buổi 5, chặng 3–4 (tương lai hoàn thành "sẽ đã" với by; tương lai tiếp diễn "sẽ đang"; tương lai hoàn thành tiếp
  diễn "sẽ đã đang" với hai câu hỏi; ví dụ chuyến đi Tây Ban Nha) và Buổi 6, chặng 1–2 (bài C, D; vị trí probably).
- Tệp: `days.txt` khối `#D 34` (5 thẻ: sẽ đã; sẽ đang, kể cả câu hỏi lịch sự Will you be using…?; sẽ đã đang; chọn thì nào;
  vị trí probably), 10 từ (complete, submit, expand, manage, train; project, target, quarter, milestone, trainee; IPA
  Oxford BrE), 6 I, 8 Q, 5 B, 5 F, 3 D, 1 M; `book_items.py` mục `F4C` (bài C, gõ) và `F4D` (bài D 1–10, gõ);
  `lecture_w3d4.py`; `tests/test_lesson_w3d4_quality.py`; `build.py` thêm 34; test seed 67 bài, Tuần 3 = 4; frontend
  WORD_PICTURE 10 từ.
- Đáp án sách: C 1 have been, 2 be, 3 won't be, 4 be, 5 sách in "studying" là lỗi in (chỗ trống đứng trước studying):
  app nhận "have been". D theo sách; D7 nhận thêm probably will have passed, D9 nhận thêm will have worked, C3 nhận thêm
  am not (các lời giải ghi "Đáp án bài thi").
- Chỉnh so với lớp (thêm điểm 14 vào `docs/WEEK3_PLAN.md`): probably đứng sau will trong câu khẳng định, trước won't trong
  câu phủ định (chuẩn Swan và đáp án sách); "probably will" ghi chú là có gặp khi nhấn mạnh.
- Soát cấp cao: sửa 11 điểm: "by, không dùng in" chỉ áp cho mốc là một thời điểm (in + khoảng thời gian vẫn đúng); câu
  "I'll be on holiday" không phải tương lai tiếp diễn, đổi thành "I'll be travelling around Spain"; bỏ thứ hạng "tương lai
  hoàn thành dùng nhiều thứ hai" (không có dữ liệu), chỉ nói tương lai đơn dùng nhiều nhất, hiếm nhất là sẽ đã đang;
  "sẽ đã đang" thường (không bắt buộc) còn tiếp; dịch "probably" là "chắc là".
- Kiểm tra: test đầy đủ đúng 31 lỗi cũ; xem trước 23 slide sạch; audio buổi 1 (6:59), buổi 2 (9:36). Soát 87 đoạn: một
  chỗ giọng đọc chèn âm lạ (buổi 1, 2:55); đã đổi câu, ghi lại buổi 1, soát lại 35/35 khớp.
- Tiếp theo: Ngày 5 (từ vựng Thời gian và Công việc, C1&C2 Unit 6 bài A–D).

## Tuần 3 · Ngày 5: Thời gian và công việc (build day 35, lesson id 68; ngày từ vựng)

- Nguồn: Buổi 6, chặng 2–4 (bộ lọc "vàng và cám"; on time / in time; temporary / provisional; prompt / quick;
  long-standing; span; mẹo "danh từ gốc + có tính"; effective / efficient; make someone redundant; be headhunted;
  nâng cụm job opportunities; luyện phát âm: đọc rõ từng âm, nhại khẩu hình).
- Cấu trúc như Tuần 2 Ngày 5 (`vocab_day`): `scripts/g1/day35.py` (SECTIONS bài A–D của C1&C2 Unit 6 + DAY với 33 từ
  trong 5 buổi: 7, 8, 8, 6, 4), `scripts/g1/lecture_w3d5.py` (PRON Oxford BrE, NOTES, 5 bài giảng, TITLES, reshape);
  `days56.py` thêm DAYS[35]; `book_items.py` thêm _S35; `build.py`: DAYNO/WEEK 35, `VOCAB_W2[35] = W3D5`;
  `tests/test_lesson_w3d5_quality.py`; test seed 68 bài, Tuần 3 = 5, g1-d35 vào danh sách ngày từ vựng; frontend
  WORD_PICTURE 33 từ.
- Đáp án sách (trang 286): A temporary, timely, seasonal, punctual, simultaneous, obsolete, provisional, overdue;
  B era, spell, century, millennium, frequency, stint/spell, span, phase; C 1B 2B 3A 4A 5B 6B 7B 8A 9B 10B 11A 12A 13B 14B;
  D multinational, marketing, consultant, executive, effective, efficient, redundant, leave, strike, fire, headhunted,
  sacked. Ghi chú buổi 6 ghi câu C7 là chronological; đáp án sách và câu văn là permanent; app theo sách.
- Không dạy: cụm động từ, thành ngữ (bài F trở đi), bài E; các từ "cám" (spell, stint, millennium, century, vintage,
  antique, lifetime, anachronism, interval, abrupt, contemporaries, lapse) chỉ gặp trong bài tập.
- Soát cấp cao: sửa 15 điểm, chủ yếu chỉnh các nhận định của lớp cho đúng từ điển: make someone redundant là cắt giảm
  vì không còn cần vị trí, không phải "fire nói trang trọng" (fire là đuổi vì lỗi; trang trọng là dismiss); bỏ ý "on time
  ở phương Tây là đến sớm"; temporary là ngắn rồi hết (a temporary solution vẫn đúng), provisional là tạm cho đến bản
  chính thức; vintage car là xe cổ (nhất là 1919–1930), antique dùng cho đồ gỗ, trang sức; prompt là không chậm trễ,
  quick không sai; câu nâng cấp dùng "Highly skilled workers … headhunted".
- Kiểm tra: test đầy đủ đúng 31 lỗi cũ; xem trước 62 slide sạch (thêm hình cho temporary, permanent, frequency);
  audio 5 buổi: 6:16, 7:30, 7:12, 5:32, 4:50; soát 216/216 đoạn tiếng Việt khớp (`/tmp/aud/verify35.py` có thử lại khi
  Gemini báo 503); g1-d35=created; frontend đã deploy.
- Tiếp theo: Ngày 6 (đọc: Living with artificial intelligence, Cam 18 Test 2 Passage 2).

## Tuần 3 · Ngày 6: Đọc Living with artificial intelligence (build day 36, lesson id 69; ngày đọc)

- Nguồn: Cam 18 Test 2 Passage 2 (trang 43–47, đáp án trang 122); phương pháp Buổi 6 chặng 5–6 (bản đồ của bài: tóm
  tắt từng đoạn để tìm ngay chỗ có đáp án; Yes/No/Not Given chia cụm, No cần ý ngược, Not Given thiếu một cụm, bẫy
  giữ chữ của bài rồi ghép ý mới; điền tóm tắt nhìn loại từ quanh chỗ trống; đếm câu sai rồi chữa đúng bước hỏng) và
  chuỗi từ khóa của Buổi 4.
- Cấu trúc như Tuần 2 Ngày 6: `scripts/g1/day36.py` (PARAS 1–11 dựng lại từ OCR, TEXT, MC_QS 14–19 bằng `abcd`,
  YN_QS 20–23 bằng `ynng`, SUM_QS 24–26 bằng `pick`: mỗi câu năm trong sáu cụm A–F, giữ chữ cái của sách, bỏ một cụm
  chắc chắn không hợp: câu 24 bỏ E, 25 bỏ D, 26 bỏ F; SECTIONS rỗng; DAY với 16 từ trong 2 buổi, 3 bài đọc P1–P3,
  2 bài chuỗi từ khóa), `scripts/g1/lecture_w3d6.py` (PRON Oxford BrE, NOTES, READ_1, SITTING_1/2, READ_2,
  reshape, finish). Đăng ký: days56 DAYS[36]; build.py DAYNO/WEEK 36, `VOCAB_W2[36] = W3D6`, `if n == 36:
  W3D6.finish(...)`; test `tests/test_lesson_w3d6_quality.py`; test seed 69 bài, Tuần 3 = 6, g1-d36 vào danh sách
  ngày từ vựng; frontend WORD_PICTURE 16 từ.
- Thứ tự trong ngày: Đọc chủ động 1 (tiêu đề và phụ đề, đoạn 1–2 bằng para_filter, ví dụ minh họa cho ý nào, bốn bước
  với câu hỏi theo đoạn; tự viết chuỗi đoạn 3–6) → 2 buổi từ → Đọc chủ động 2 (Yes/No/Not Given theo cụm với ba câu
  tự đặt, không phải câu của đề; loại từ quanh chỗ trống; will / may / could; đếm câu sai; tự viết chuỗi đoạn 7–11)
  → 3 buổi câu hỏi.
- Đáp án sách: 14 C 15 A 16 B 17 D 18 C 19 D 20 YES 21 NOT GIVEN 22 NO 23 YES 24 C 25 A 26 E.
- Từ (không trùng bài nào khác, test kiểm): accomplishment, restriction, tackle, coexistence, specify, align, amplify,
  steer; autonomy, sacrifice, take for granted, far-fetched, input, deprive, set aside, self-interest (coexistence,
  far-fetched chỉ cần nhận ra). constraint, discriminate đã có ở bài trước nên không dạy lại.
- Soát cấp cao: sửa khoảng 20 điểm. Sau `level of` không bắt buộc danh từ không đếm được (số nhiều vẫn đứng được), nên
  câu 26 loại C bằng ý; loại từ chỉ gạch bớt vài cụm, không còn "một, hai lựa chọn"; câu hỏi «vì sao người viết nhắc
  tới» thường (không phải luôn) minh họa ý ngay trước hoặc ngay sau; câu 16 không gọi tên đoạn; will là dự đoán chắc
  chắn, câu ví dụ đổi sang câu không có điều kiện (đoạn 2 mở bằng If so); giữ may trong phép so sánh bộ não; Midas
  không "quên bữa sáng" mà điều ước nói không rõ; chuỗi mẫu bỏ con số, tên riêng; câu Not Given mẫu đổi sang "patients
  prefer it to doctors"; nhiều chỉnh lời Việt (gác lại bất đồng, khiến người ta thiếu ngủ, hệ thống chăm sóc sức khỏe
  công của Anh).
- Lời đọc: "AI" trong câu tiếng Việt bị giọng Việt đọc thành "ai", nên lời đọc nói "trí tuệ nhân tạo" (slide vẫn ghi
  AI); "y tế" có chữ y đứng riêng, tránh; "lan man" bị nhận là tiếng Anh, đổi "tràn lan".
- Kiểm tra: test đầy đủ đúng 31 lỗi cũ; xem trước 38 slide sạch (chỉ còn các cảnh báo giả đã biết của Tuần 2 Ngày 6:
  chữ tô màu nối dòng trong para_filter, tiêu đề cột 10px); audio 4 buổi: 4:01, 4:53, 4:36, 4:33; soát 127/127 đoạn
  tiếng Việt khớp. Lúc soát, gemini-3.8-flash báo 503 liên tục và có lần treo: `/tmp/aud/verify36.py` mới có timeout
  60 giây mỗi lần gọi, ghi kết quả từng đoạn vào `/w/res36.jsonl` (chạy lại thì bỏ qua đoạn đã xong) và dùng
  gemini-3.5-flash (124 đoạn; 3 đoạn đầu do 3.8-flash). g1-d36=created; frontend đã deploy.
- Tiếp theo: Ngày 7 (nghe: Working at Milo's Restaurants, Cam 18 Test 2 Part 1; lời trong /tmp/c18a a-106 dòng 5 đến
  a-107 dòng 46).

## Mở đăng ký tài khoản (12/2026)

- Trước đây `POST /auth/signup` trả 403 `registration_closed` ngay khi đã có một tài khoản (commit a49ba86 biến app
  thành "ứng dụng riêng một người"). Giờ ai cũng đăng ký được; giao diện đăng ký ở `/support-language` (frontend) đã có sẵn
  và đã xử lý các mã lỗi, không cần sửa.
- Backend (`app/api/routers/auth.py`): khôi phục kiểm tra chống lạm dụng (`abuse.check_signup`: chặn email tạm, một hộp thư
  một tài khoản kể cả bí danh `+`, tối đa `signup_per_ip_daily` = 5 tài khoản mỗi mạng mỗi 24 giờ, admin chỉnh được) và
  `abuse.remember` (lưu dấu trình duyệt, mạng ở dạng băm để đếm giới hạn). Vai trò: tài khoản đầu tiên của CSDL rỗng là
  `admin`, mọi người sau là `learner`.
- Công tắc: biến môi trường `SIGNUP_OPEN` (mặc định true). Đặt `SIGNUP_OPEN=false` trong `/opt/haru-ielts/compose.env` rồi
  `up -d --no-deps api worker` để đóng lại; tài khoản đã có không đổi.
- Chi phí AI của tài khoản mới vẫn bị chặn theo ngày cho mỗi người: nói 20 phút (`CONVERSATION_DAILY_MINUTES`),
  thuyết trình 15 lượt, chấm bài viết, dàn ý, bài luận theo `*_PER_DAY`. Tính phí và dùng thử vẫn tắt (`ensure_feature` trả
  None, `BILLING_ENABLED=false`) và các nguồn tài liệu (nghe, bình luận, đề thật) vẫn mở cho mọi người (`BILLING_PRIVATE_SOURCES=false`).
  Nếu muốn đóng các nguồn có bản quyền chưa rõ cho người học, đặt `BILLING_PRIVATE_SOURCES=true`.
- Test: `tests/test_signup_open.py` (5 test, không cần CSDL).

## Sửa nhanh 04/12/2026: nút đăng ký, chương trình bắt đầu từ Tuần 1, bố cục máy tính

- **Đăng ký** (frontend 4f57312): trang `/support-language` có sẵn biểu mẫu đăng ký nhưng không có gì chuyển `mode` sang `signup`. Đã thêm dòng "Chưa có tài khoản? Tạo tài khoản" và chiều ngược lại.
- **Chương trình bắt đầu từ Tuần 1 · Ngày 1**:
  - Dữ liệu (sửa trực tiếp trong DB, không có trong seed): 42 bài B1 cũ (`b1-u01…u42`, sort_order 1–42) được cộng 1000 vào sort_order, nên đứng sau toàn bộ khóa g1 (sort_order 100+).
  - **Lưu ý**: lesson_seed chỉ ghi lại bài có thay đổi nội dung. Nếu một file `app/seed/lessons/b1-*.json` bị sửa, sort_order của bài đó sẽ trở về 1–42. Khi đó cần sửa luôn sort_order trong file seed (cộng 1000), sau khi kiểm tra `billing_catalog`/`held.label_for` (giá mở bài dựa vào sort_order).
  - Code (backend 2c7d9c8, `get_my_plan`): bài kiểm tra đầu vào `g1-entry-test` được bỏ khỏi lựa chọn "bài tiếp theo", vì kiểm tra đầu vào làm riêng ở onboarding.
- **Màn hình máy tính** (frontend b9245b4): `/today` chỉ chia hai cột khi có danh sách "Thêm nếu còn thời gian"; nếu không, thẻ lâu đài được căn giữa. Tên bài trong thẻ "Buổi hôm nay" hiện tối đa 2 dòng thay vì cắt ngang.

## Tuần 3 · Ngày 7: Nghe Working at Milo's Restaurants (build day 37, lesson id 70; ngày nghe)

- **Nguồn**: Cambridge IELTS 18, Test 2, Listening Part 1 (điền ghi chú, câu 1–10; đề trang 32–33, script trang 104–105, đáp án trang 121).
  - Lời thoại 41 lượt, đúng script của sách; lượt cuối dừng đúng chỗ sách cắt. App đọc bằng 2 giọng: F = nhân viên tuyển dụng, M = người xin việc.
  - Đáp án theo sách: training, discount, taxi, service, English, Wivenhoe, equipment, 9.75, deliveries, Sunday.
- **Files**: `scripts/g1/day37.py`, `scripts/g1/lecture_w3d7.py`, `tests/test_lesson_w3d7_quality.py`.
  - Đăng ký ở `days56` (`DAYS[37]`), `book_items` (`SECTIONS += _S37`), `build.py` (`DAYNO`/`WEEK`/`VOCAB_W2`, hook `W3D7.finish`).
  - Seed test: 70 bài, Tuần 3 = 7, thêm "g1-d37" vào danh sách bỏ qua.
  - Frontend: WORD_PICTURE cho 14 từ.
- **Thứ tự 5 buổi**:
  1. Từ để nghe trước · phúc lợi và yêu cầu: provide, vacancy, reputation, requirement, reference, employee, demanding.
  2. Từ để nghe trước · các vị trí tuyển dụng: supervisor, responsibility, portion, procedure, stock, delivery, straightforward (chỉ cần nhận ra).
  3. Nghe chủ động: bài giảng PRE, sau đó bài nghe `G1D37L1` (10 câu chọn, mỗi câu 3 phương án sai lấy từ chính bài nghe).
  4. Rèn luyện · gõ lại 10 đáp án `G1D37KLT-1…10`. Câu 8 nhận cả `9.75` lẫn `£9.75`; bộ chấm không phân biệt hoa/thường.
  5. Nghe lại: bài giảng POST đối chiếu đáp án, kèm bài viết `G1D37M1`.
- **Phương pháp**: PRE dạy ba việc, toàn bộ ví dụ tự đặt, không lộ đáp án:
  1. đọc ghi chú trước và đoán loại từ;
  2. ba bẫy: câu trả lời phủ định, nhiều con số, câu sau giới hạn câu trước;
  3. chép đúng từ: số nhiều, chính tả tên được đánh vần, giới hạn số từ, con số.
  
  POST chỉ đọc to câu đúng.
- **Rà soát (senior)** đã sửa:
  - ví dụ của provide và delivery làm lộ đáp án câu 1 và câu 9;
  - nghĩa "stock" đổi từ "hàng tồn" thành "hàng trong kho";
  - responsibility có 6 âm tiết;
  - bỏ gợi ý phát âm sai của procedure;
  - bản dịch câu 4 giữ chữ "dịch vụ";
  - lời giải câu 10 thêm lý do Saturday sai;
  - nhãn family.
- **Kiểm tra**:
  - Toàn bộ test giống 31 lỗi cũ.
  - Xem trước bài giảng không có lỗi tràn khung hay chồng chữ. Chữ 10,5px trong story_strip là kiểu chung của các ngày trước.
  - Audio 4 bài giảng (s1 259 s, s2 276 s, s3 198 s, s5 213 s) đã kiểm bằng `verify37.py`.

## /today cho tài khoản mới và màn hình máy tính (04/12/2026, tối)

- **Nguyên nhân thẻ "Buổi hôm nay" biến mất**:
  - Container chạy với `BILLING_ENABLED=true`, vì `.env.prod` lấy từ Haru Korean.
  - Router billing của bản IELTS đã tách ra, nên học viên không mua được gói nào.
  - Với cấu hình đó, học viên chỉ mở được bài có sort_order ≤ 19. Trước đây đó là Unit 1–19; sau khi các Unit chuyển xuống sau khóa (1001+), tài khoản mới không mở được bài nào.
- **Đã sửa**:
  - `deploy/docker-compose.ielts.yml` đặt `BILLING_ENABLED: "false"` (8f10844).
  - Đã kiểm tra: tài khoản học viên mới giờ nhận Tuần 1 · Ngày 1.
  - Khi làm catalogue giá cho IELTS thì gỡ dòng này.
- **Frontend** (ef14bcc):
  - Màn hình rộng (≥1024px) luôn chia hai cột. Cột phải là `WeekPath` (src/components/today/WeekPath.tsx): các ngày của tuần đang học, đánh dấu ngày đã xong, ngày học tiếp và ngày bị khóa, kèm liên kết tới lộ trình đầy đủ.
  - Khi không có bài nào được xếp, `TodaySession` hiện nút "Mở lộ trình" thay vì không hiện gì.
- **Kiểm tra bố cục** (Playwright, dữ liệu thật của tài khoản học viên):
  - 1080×1700: lâu đài 440px bên trái, lộ trình 536px bên phải.
  - 1440×900: tương tự.
  - 390px: lộ trình xếp dưới lâu đài.

## Tuần 4 · Ngày 1: A và an (build day 41, lesson id 71)

- **Kế hoạch tuần**: `docs/WEEK4_PLAN.md`.
  - Nguồn của tuần là ghi chú Buổi 7 (mạo từ). Buổi 8 (câu điều kiện, Media) thuộc Tuần 5.
  - Bài đọc Ngày 6: *An ideal city*. Bài nghe Ngày 7: làm lại *Transport survey* với câu hỏi mới. Hai lựa chọn này người dùng chốt ngày 05/12.
- **Files**:
  - `scripts/g1/days.txt`: khối `#D 41`, gồm 4 thẻ, 10 từ (board, delay, cancel, rent, overtake / vehicle, passenger, journey, fare, airport), 8 câu I, 7 câu Q, 5 câu B, 5 câu F, 3 câu D, 1 câu M.
  - `scripts/g1/lecture_w4d1.py`: 2 bài giảng.
  - `book_items.py`: các section `A1A`, `A1B` (B2 Unit 7: A câu 4, 6, 7; B câu 1, 4, 6, 7; đáp án sách).
  - `tests/test_lesson_w4d1_quality.py`.
- **Đăng ký mới trong `build.py`**: `TOPIC_BY_WEEK[4] = "Tuần 4 · Giao thông (Transportation)"`, `BOOK_BY_WEEK[4]` (Unit 7), `EDITOR_BY_WEEK[4]`, `DAYNO[41]=1`, `WEEK[41]=4`, `WEEK2[41]=W4D1`.
- **Seed test**: 71 bài, Tuần 4 = 1.
- **Frontend**: WORD_PICTURE cho 8 từ. `cancel` và `vehicle` đã có sẵn nên không thêm.
- **Lời giảng**: giọng đọc không đọc được chữ cái đứng một mình, nên lời giảng gọi hai mạo từ này là "mạo từ ây" và "mạo từ en" (giọng Việt đọc). Ví dụ có a/an chỉ nằm trong câu tiếng Anh.
- **Rà soát (senior), đã sửa**:
  - các câu có hai đáp án đều đúng: *The bicycle…* (the + số ít chỉ cả loại), *at university* (kiểu Anh), *the airport…*, *wear uniform*;
  - câu F thiếu gợi ý nên nhận cả *one*: đã thêm "(a / an)";
  - *stomach ache* trong tiếng Anh–Anh thường không đếm được: chỉ dạy *a headache*;
  - đổi "luôn số nhiều" thành "cách tự nhiên nhất là số nhiều";
  - bỏ con số "chín phần mười" vì không có nguồn;
  - bỏ câu của sách bị đọc trước (*waiter*, *unique opportunity*): thay bằng *My brother works as a chef*, *It was a unique experience*;
  - "bồi bàn" → "đầu bếp" (đổi theo ví dụ mới).
- **Kiểm tra**:
  - Toàn bộ test giống 31 lỗi cũ.
  - Xem trước bài giảng không có lỗi tràn khung hay chồng chữ. Nhãn 10px viết hoa là kiểu chung của các ngày trước.
  - Audio s1 405 s, s2 528 s. Bản s2 thu lại sau khi sửa một câu mà giọng đọc bỏ mất phần tiếng Việt. Đã kiểm 88 câu bằng `verify41.py`:
    - Các câu còn báo lệch đều do bộ nhận giọng ghi "ây" thành *a* và "en" thành *an*, tức đúng âm mạo từ cần đọc.
    - Một số câu lệch do ranh giới đoạn cắt ngay trước chữ *app*.
    - Không có câu nào đọc sai.

## Tuần 4 · Ngày 2 và Ngày 3: The; không dùng mạo từ (build day 42 và 43, lesson id 72 và 73)

- **Ngày 2 (the)**: `#D 42`, `lecture_w4d2.py`, book_items `A2A`/`A2B` (A câu 1, 3, 10; B câu 2, 5, 8, 10), `tests/test_lesson_w4d2_quality.py`.
  - 4 thẻ: the với số ít và số nhiều, nhắc lần hai; xác định qua ngữ cảnh, người nói, câu trước (chuỗi danh từ cho Coherence); thứ duy nhất; các nhóm cố định.
  - 10 từ: park, brake, queue, transport (động từ, /trænˈspɔːt/), navigate / ferry, platform, motorway, port, coast.
  - `harbour` bị thay bằng `port` vì `harbour` đã gắn nhãn recognize ở bài B1 Unit 9 (`test_vocab_priority`).
- **Ngày 3 (không mạo từ)**: `#D 43`, `lecture_w4d3.py`, book_items `A3A`/`A3B` (A câu 2, 5, 8, 9; B câu 3, 9), `tests/test_lesson_w4d3_quality.py`.
  - 4 thẻ: khái niệm chung (education theo ba nghĩa); chất liệu và đơn vị đếm (a grain of, a speck of, a piece of; hair có hai nghĩa); nơi chốn theo mục đích tách riêng với cụm đi lại cố định (go home, by bus, on foot); ba bước chọn mạo từ.
  - 10 từ: traffic, luggage, fuel, congestion, petrol (danh từ, dùng không đếm được) / cycle, emit, pollute, invest, reduce.
- **Giọng đọc chữ the**: khi chữ *the* đứng một mình trong câu tiếng Việt, giọng Việt đọc thành "thể" (bộ kiểm audio bắt được ở Ngày 2).
  - Từ nay lời giảng gọi là "mạo từ đờ", tương tự "mạo từ ây", "mạo từ en". *the* nằm trong cụm tiếng Anh (*the tickets*, *the moon*) vẫn để nguyên.
  - Đã sửa cả Ngày 1–3 và thu lại audio: 71 s1, s2; 72 s1, s2; 73 s1, s2.
  - Script dùng để sửa: `/tmp/thefix2.py`. Script dùng để kiểm: `/tmp/thecheck.py` (liệt kê *the* nằm trong đoạn giọng Việt đọc).
- **Rà soát (senior), đã sửa**:
  - Ngày 2:
    - vùng địa lý và nhạc cụ không phải lúc nào cũng có the (*Siberia*, *plays guitar in a band*);
    - đề Listening hai từ: viết hay không viết the thường đều được chấp nhận;
    - câu F có gợi ý "(a / an / the)" và mốc thời gian;
    - tiếng Việt vẫn có loại từ đứng trước danh từ (con, cái): sửa thành "không có mạo từ tương đương the".
  - Ngày 3:
    - 4 câu có hai đáp án đều đúng (*an education*, *on the train*, *a hospital*);
    - bước 1 của quy trình: nếu danh từ đã được xác định thì sang bước 2 (*the traffic on our street*);
    - *education* đi với a nhưng không có số nhiều;
    - *invest* thường (không phải luôn) đi với in;
    - "lúc sáu tuổi" → *start school at the age of six*;
    - giọng văn: "tệ quá" → "rất tệ".
- **Kiểm tra**:
  - Toàn bộ test giống 31 lỗi cũ.
  - Xem trước bài giảng của Ngày 2 và 3 không có lỗi tràn khung hay chồng chữ.
  - Audio đã kiểm bằng `/tmp/aud/verifyW4.py`, gộp ba bài và chỉ lấy bản mới nhất của mỗi buổi. Thời lượng: 71 s1 394 s; 72 s1 417 s, s2 429 s; 73 s1 364 s, s2 477 s.
    - Kết quả: 217 đoạn, không câu nào đọc sai.
    - Những đoạn còn báo lệch đều do bộ nhận giọng ghi "đờ" thành *the*, "ây" thành *a*, "en" thành *an*, tức đúng âm mạo từ cần đọc.

## Tuần 4 · Ngày 4: Lượng từ, danh từ không đếm được, danh từ sau of (build day 44, lesson id 74)

- **Tệp**: `#D 44`, `lecture_w4d4.py`, `tests/test_lesson_w4d4_quality.py`, book_items `A4C`/`A4E`, StoryArtWords (W4 D4).
  - 4 thẻ:
    - lượng từ (many, much, a lot of, a few, few, a little, little, enough);
    - danh từ không đếm được và danh từ luôn số nhiều (information, advice, knowledge, luggage, news; jeans, glasses);
    - danh từ sau of, for và phép liệt kê;
    - soát lỗi cả đoạn theo hai bước.
  - 10 từ: infrastructure, accommodation, freight, equipment, safety / regulate, curb, restrict, maintain, upgrade.
- **Bài sách (B2 Unit 7)** đều chuyển thành câu chọn, vì một ô điền có thể nhận nhiều cách viết:
  - **C (trang 44)**: tìm từ thừa. Mỗi dòng có các từ của chính dòng đó làm phương án. Dòng 1 đổi phương án nhiễu *many* thành *appear*.
  - **E (trang 45)**: sửa lỗi, 10 câu. Đáp án: an, informations, glasses, was, hairs, a jean, Much, knowledges, are, another. Lời giải theo ghi chú Buổi 9.
- **Số trang**: trang PDF của B2 bằng trang in cộng 1 (trang 44 in = PDF 45). Đã sửa nhãn trang của A1–A3 và ghi chú trong `docs/WEEK4_PLAN.md`.
- **Slide quy tắc** hiện *a / an / the*, không hiện cách đọc (ây, en, đờ). Lời đọc vẫn dùng "mạo từ ây / en / đờ". Ngày 1 vì thế được thu lại: 71 s1 398 s, s2 525 s.
- **Rà soát (senior), đã sửa**:
  - *a few / few*: nghĩa tích cực và tiêu cực, không phải "đủ hay không đủ";
  - *much* chủ yếu dùng trong câu phủ định và câu hỏi; câu khẳng định dùng *a lot of*;
  - liệt kê chặt và lỏng đều đúng;
  - *another* + số (*another three days*);
  - câu F về *jeans* có mốc "now"; câu F về thời gian viết lại cho có một đáp án;
  - lý do *trousers* chỉ nói về số nhiều, không nói rộng hơn.
- **Kiểm tra**:
  - Toàn bộ test giống 31 lỗi cũ.
  - Xem trước bài 74 không có lỗi tràn khung hay chồng chữ (chỉ còn báo nhầm nhãn 10px).
  - Audio 74: s1 430 s, s2 486 s.
  - Kiểm bằng `/tmp/aud/verifyW4b.py` (bài 71 và 74, 162 đoạn; kết quả `/w/resW4b.jsonl`). Không câu nào đọc sai: 7 đoạn báo lệch đều do bộ nhận giọng ghi "ây/en/đờ/ét" thành *a/an/the/s*.
- **Tiếp theo**: Ngày 5, ngày từ vựng, theo Destination C1&C2 Unit 8 (Movement and transport, bài A–D) và Buổi 9. Danh sách từ ở `docs/WEEK4_PLAN.md`.

## Tuần 4 · Ngày 5: Chuyển động và giao thông (build day 45, lesson id 75; ngày từ vựng)

- **Tệp**: `day45.py` (DAY và SECTIONS), `lecture_w4d5.py` (ba bài giảng viết tay), `tests/test_lesson_w4d5_quality.py`.
  - Đăng ký: `days56.py` (`DAYS[45]`), `book_items.py` (`_S45`), `build.py` (`VOCAB_W2[45] = W4D5`, `DAYNO[45] = 5`, `WEEK[45] = 4`).
  - `tests/test_lesson_seed.py`: 75 bài; `g1-d45` vào danh sách ngày từ vựng (chỉ có bài đọc và bài gõ).
  - StoryArtWords: thêm hình cho 14 từ mới. accelerate và commute đã có hình từ trước.
- **16 từ, ba buổi** (kế hoạch ghi hai buổi; chia ba cho nhẹ hơn):
  - Buổi 1, chọn động từ theo người đi: grab, slip, wander; creep và stride gắn nhãn `recognize` (chỉ cần nhận ra).
  - Buổi 2: approach, accelerate, ascend, descend.
  - Buổi 3: commute, destination, route, migrate, legroom, pedestrian, cargo; thêm hàng vé a return / a single (Anh–Anh) so với round trip (Anh–Mỹ).
  - accelerate (Tuần 2) và commute (Tuần 3) được nhắc lại, lời giảng nói rõ là gặp lại.
- **Bài sách** (C1&C2 Unit 8; trang PDF = trang in + 2; đáp án trang in 288–289):
  - A: 26 câu gõ, chia ba phần `W8A1`/`W8A2`/`W8A3`. Nhận thêm các đáp án lớp chấp nhận: A9 grabbed, clutched; A16 had marched; A18 leaped.
  - B: đoạn 1–4 thành `W8B1`–`W8B4` (15 câu gõ). Bỏ đoạn 5 (nhập cư).
  - C: 8 câu gõ; jet lag nhận cả jetlag, jet-lag.
  - D: 11 câu chọn. Bỏ câu D10, vì theo Anh–Mỹ round trip cũng có thể là tên vé, nên câu có hai đáp án.
- **Đính chính so với ghi chú lớp**:
  - cargo là hàng chở trên tàu thủy, máy bay; load là thứ một chiếc xe (nhất là xe tải) đang chở.
  - Không nhắc lại câu "with before thì gần như luôn dùng quá khứ hoàn thành".
- **Rà soát (senior), đã sửa**:
  - chỉ động từ approach không cần to; danh từ thì có (an approach to the problem);
  - đuôi -ed sau /t/, /d/ đọc /ɪd/ (accelerated);
  - skid, pedestrian, roam, clutch: bỏ "chỉ", "luôn", "vì sợ mất";
  - ví dụ riêng, tránh lặp tín hiệu của bài D: a load of bricks, steer a boat; câu velocity đổi sang tên lửa;
  - creep và stride không vào phần nói lại;
  - câu mẫu dùng route đúng nghĩa; bỏ chữ "sách" trong lời giải.
- **Kiểm tra**:
  - Toàn bộ test giống 31 lỗi cũ.
  - Xem trước 38 slide không có lỗi tràn khung, chồng chữ hay lỗi script; chỉ còn báo nhầm nhãn 10px.
  - Audio 75: s1 458 s, s2 358 s, s3 589 s. Kiểm bằng `/tmp/aud/verifyW45.py` (150 đoạn, kết quả `/w/resW45.jsonl`). Không câu nào đọc sai.
    - Một đoạn báo thiếu ba chữ cuối ("hiểu được một ý", buổi 1). Thời lượng đoạn đó khớp tốc độ đọc của các câu bên cạnh, nên đây là bộ nhận giọng cắt đuôi, không phải giọng đọc bỏ chữ.
- **Tiếp theo**: Ngày 6, bài đọc An ideal city (Cam 18 Test 2 Passage 3, câu 27–40).

## Tuần 4 · Ngày 6: Đọc An ideal city (build day 46, sort 146)

- **Tệp**: `day46.py` (DAY và SECTIONS), `lecture_w4d6.py`, `tests/test_lesson_w4d6_quality.py`.
  - Đăng ký: `days56.py` (`DAYS[46]`), `book_items.py` (`_S46`), `build.py` (`VOCAB_W2[46] = W4D6`, `DAYNO[46] = 6`, `WEEK[46] = 4`, hook `n == 46` → `W4D6.finish`).
  - `tests/test_lesson_seed.py`: `g1-d46` vào danh sách chỉ có bài đọc và bài gõ.
- **7 phần**: bản đồ của bài (đoạn 1–2) / từ đoạn 1–4 / từ đoạn 4–11 / cách làm True, False, Not Given và giới hạn một từ / câu 27–33 / câu 34–40 (tóm tắt, một từ) / mạo từ của bài đọc.
- **16 từ**: transition, displacement, extinction, safeguard, catastrophe, excessive, renowned, discipline, assemble, implement, integrate, renovation, contemporary, sustainable; embody và subdivision gắn `recognize`.
- **Đáp án**: TFNG 27–33 = NG, NG, T, F, T, NG, F; tóm tắt 34–40 có trong bài. Trang đáp án không có trong bản PDF trên Drive, nên đáp án được đối chiếu với chính bài đọc.
- **Sửa khi kiểm tra**: lời đọc không được có cụm tiếng Anh từ 3 chữ trở lên ("Leonardo da Vinci" thành "Leonardo"); lời giải không dùng chữ "ghi chép" (`test_learner_voice`), đổi thành "ghi lại".
- **Chưa kiểm**: IPA viết theo quy ước Oxford (Anh–Anh) nhưng chưa mở được trang từ điển để đối chiếu; audio chưa nghe (thu ở lần mở đầu tiên); chưa xem slide trên màn hình; chưa thêm hình StoryArtWords cho từ mới.

## Tuần 4 · Ngày 7: Nghe lại Transport survey, câu hỏi mới (build day 47, sort 147)

- **Tệp**: `day47.py` (lời thoại lấy từ `day89.DAYS[11]`, 41 lượt), `lecture_w4d7.py` (ba bài giảng viết tay), `tests/test_lesson_w4d7_quality.py`.
  - Đăng ký giống Ngày 6 (`DAYS[47]`, `_S47`, `VOCAB_W2[47] = W4D7`, `DAYNO[47] = 7`, `WEEK[47] = 4`, hook `n == 47`).
  - `tests/test_lesson_seed.py`: 77 bài, Tuần 4 = 7 bài, `g1-d47` vào danh sách miễn.
- **5 phần**: từ để nghe lại (dentist, check-up, comment, floor, hall, keen; các từ khảo sát đã dạy ở g1-d11) / chuẩn bị rồi nghe (G1D47L1) / gõ 10 đáp án (`W7L`) / đối chiếu đáp án, mạo từ (`W7A`, 9 câu) và thì của bốn tuần (`W7T`, 6 câu) / Vận dụng M1.
- **10 ghi chú mới**, nói lại bằng chữ khác (purpose → reason, gave up → stopped, mostly → mainly, avoids → not keen on). Đáp án: DW30 7YZ, 24th April, dentist, parking, Claxby, late, evening, supermarket, pollution, storage; đều đối chiếu với lời thoại (test kiểm).
- Bài giảng trước khi nghe chỉ dùng ví dụ tự đặt; test kiểm không đáp án nào xuất hiện trong đó. Câu tiếng Anh trích sau khi nghe đều có nguyên văn trong lời thoại.
- `DAY["book"]` ghi trang 10–11 là ước đoán (chỉ biên tập viên thấy).
- **Kiểm tra**: toàn bộ test giống 31 lỗi cũ (đã so với bản đang chạy). Seed: 77 bài; G1 1415 bài tập.
- **Chưa kiểm**: như Ngày 6 (IPA, audio, slide trên màn hình, hình từ mới).
- **Tiếp theo**: Tuần 4 xong. Tuần 5 chưa có kế hoạch.

## Tuần 5 · Kế hoạch (27/12/2026, chưa build)

- **Kế hoạch tuần**: `docs/WEEK5_PLAN.md`. Chủ đề The Media; ngày build 51–57.
  - Nguồn ngữ pháp: Buổi 9 chặng 5–7 và Buổi 8 (câu điều kiện 0, 1, 2, 3, hỗn hợp 3–2 và 2–3, biến thể loại 1, đảo ngữ). Bài sách theo syllabus: B2 Unit 9 C, G, H, I; C1&C2 Unit 10 A–D. Không dạy unless / in case / provided (thầy không dạy, không có trong syllabus), không dạy cụm động từ của Unit 10.
  - Ngày 1 `if` "nếu" và loại 0–1 (bài C) · Ngày 2 loại 2 · Ngày 3 loại 3 · Ngày 4 hỗn hợp, đảo ngữ, ôn (H, I) · Ngày 5 từ vựng Unit 10 (16 từ, 3 buổi) · Ngày 6 đọc Cam 19 Test 1 Passage 3 *The persistence and peril of misinformation* · Ngày 7 nghe Cam 15 Test 3 Part 3 (Hazel và Tom phân tích bài báo). Hai đề Cam do người dùng chọn ngày 27/12.
  - 17 điểm cần chỉnh trong ghi chú Buổi 8, 9 (cuối file kế hoạch), gồm were/was, could/would/might, ví dụ lỡ xe buýt phải là loại 3, mẹo "phân vân thì loại 3", bài C câu 4 và 7, bài H câu 4.
- **Đáp án hai đề Cam** lấy từ các trang giải đề công khai, khớp ít nhất hai nguồn: Reading 27 D 28 A 29 C 30 D 31 G 32 J 33 H 34 B 35 E 36 C 37 YES 38 NG 39 NO 40 NG; Listening 21 page 22 size 23 graphics 24 structure 25 purpose 26 assumptions 27 A 28 C 29 C 30 B.
- **Chưa có**: bản sách của Cam 19 Test 1 Passage 3 và Cam 15 Test 3 Part 3 (Drive chỉ có Cam 18; Mac có Cam 17–21, không có Cam 15). Cần trang đề, script, trang đáp án trước khi viết Ngày 6, 7. Đáp án sách B2 Unit 9 và key C1&C2 Unit 10 cần mở khi viết Ngày 1–5 để chốt các điểm 5, 12.
- **Tiếp theo**: chờ người dùng duyệt kế hoạch, rồi build Ngày 1 theo quy trình các tuần trước (soát cấp cao từng ngày).

## Tuần 5 · Ngày 1: if "nếu" và câu điều kiện; loại 0 và loại 1 (build day 51, sort 151)

- **Tệp**: `#D 51` trong `scripts/g1/days.txt`, `scripts/g1/lecture_w5d1.py` (2 bài giảng viết tay), section `B9C` cuối `book_items.py`, `tests/test_lesson_w5d1_quality.py`.
  - Đăng ký trong `build.py`: `import lecture_w5d1 as W5D1`, `DAYNO[51] = 1`, `WEEK[51] = 5`, `TOPIC_BY_WEEK[5] = "Tuần 5 · Truyền thông (The Media)"`, `BOOK_BY_WEEK[5]` (B2 Unit 9), `EDITOR_BY_WEEK[5]`, `WEEK2[51] = W5D1`.
  - `tests/test_lesson_seed.py`: 78 bài, Tuần 5 = 1. Danh sách miễn của ngày từ vựng đổi sang tiền tố có gạch nối (`"g1-d5-"`… `"g1-d9-"`), vì `"g1-d5"` cũ bắt cả `g1-d51`.
- **4 thẻ**: if chỉ là "nếu" hoặc "liệu" và câu điều kiện; loại 0 (sự thật và thói quen, thay if bằng when); loại 1 (không will sau if, if đứng sau thường không dấu phẩy, if = whether thì dùng will được); biến thể loại 1 (hiện tại tiếp diễn, hiện tại hoàn thành, should trong mệnh đề if; should, can, might, câu mệnh lệnh ở vế chính; mệnh đề if còn ở hiện tại thì không phải loại 2).
- **10 từ**: publish, advertise, subscribe, edit, inform / journalist, audience, article, source, reader. Không trùng bài g1 nào khác (test kiểm). publish, report… có ở B1 Unit 21 nhưng cùng nhãn.
- **Bài sách** (B2 Unit 9 C, trang in 56, 10 câu chọn): đáp án 1 leaves, 2 'll call, 3 're taking, 4 've been, 5 find, 6 've got, 7 's been working, 8 get, 9 don't forget, 10 don't want. Câu 4 và 7 theo đáp án sách (hiện tại hoàn thành), không theo cách đọc trên lớp (điểm cần chỉnh 5). Đáp án sách chưa mở trang key, đã đối chiếu với hộp từ và ngữ pháp từng câu.
- **Soát cấp cao, đã sửa khoảng 20 điểm**: phương án sai còn bào chữa được (C3 took, C4 were → would take, would be); lý do C6 (have got = have, nghĩa hiện tại); quy tắc thẻ 4 mâu thuẫn với loại 0 (đổi thành "không phải loại 2"); thẻ 1 giải thích if "nếu" là "quá khứ, hiện tại thật, chia như câu thường" thay vì "chuyện có thật"; phần if = whether + will chuyển sang thẻ 3 (buổi 2); câu gõ F1–F3 có gợi ý để chỉ một đáp án; dấu phẩy "thường" bỏ; bài viết M hỏi một việc cụ thể hôm nay (loại 1) để tách khỏi thói quen (loại 0); "nước đá" thay "băng" trong lời Việt; vài chỉnh lời đọc.
- **Kiểm tra**: toàn bộ test giống 31 lỗi cũ của main (chạy trong image `haru-ielts-backend:local`, cài pytest lúc chạy). Test của ngày, seed, learner_voice, w4d1 đều qua.
- **Chưa kiểm**: audio (thu ở lần mở đầu tiên), slide trên màn hình, hình StoryArtWords cho 10 từ mới.
- **Tiếp theo**: Ngày 2 (loại 2) theo `docs/WEEK5_PLAN.md`.
