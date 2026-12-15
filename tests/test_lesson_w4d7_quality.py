"""Week 4 · Day 7 (build day 47, listening again, "Transport survey" with new questions): the measurable gates of lesson 44
(docs/QUALITY_LESSON44.md) applied to its three hand-written lectures, the listening method of the course, the new notes and
their key against the recording, and the articles and tenses items. Pure tests: no network, no database."""
import importlib.util
import itertools
import re
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from app.services import lecture_voice, lesson_audio, lesson_seed

G1 = Path(__file__).resolve().parents[1] / "scripts" / "g1"
sys.path.insert(0, str(G1))
_spec = importlib.util.spec_from_file_location("lecture_w4d7", G1 / "lecture_w4d7.py")
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
import day47 as D  # noqa: E402

BUNDLE = lesson_seed.load_all()
DAY = next(x.seed for x in BUNDLE.lessons if x.seed.slug.startswith("g1-d47-"))
SITTINGS = [1, 2, 4]  # the words, prepare and listen, (3 = typed answers), go over the answers
AUTHORED = {1: L.SITTING_1, 2: L.PRE, 4: L.POST}
SCRIPT = " ".join(t for _sp, t, _vi in D.TURNS)


def _lecture(n: int) -> lesson_audio.Lecture:
    vr = [NS(headword=v.headword, meaning_vi=v.meaning_vi, usage_note_vi=v.note_vi, example_en=v.example_en,
             example_vi=v.example_vi, pos=v.pos, pron_en=v.pron) for v in DAY.vocab]
    les = NS(title=DAY.title, title_en=DAY.title_en, notes=[],
             sessions=[s.model_dump(mode="json", exclude_none=True) for s in DAY.sessions])
    src, _v, _g = lesson_audio.sitting_source(les, vr, [], n)
    return lesson_audio.build_template_lecture(src)


def _minutes(script: str) -> float:
    t = 0.0
    for r in lecture_voice.split_runs(script):
        t += len(r.text.split()) / (2.4 if r.lang == lecture_voice.KO else 3.8) + r.pause_after_ms / 1000
    return t / 60


def _says(lecture: list[dict]) -> list[str]:
    return [ln["say"] for s in lecture for ln in s.get("lines", []) if "say" in ln]


def test_seed_is_sound_and_the_day_closes_week_four():
    assert BUNDLE.problems == []
    assert DAY.title == "Tuần 4 · Ngày 7 · Nghe lại: Transport survey, câu hỏi mới" and DAY.topic.startswith("Tuần 4")
    assert DAY.sort_order == 147
    titles = [s.title_vi for s in DAY.sessions]
    # the words, prepare and listen, type the answers, go over the answers, then the learner's own sentences
    assert titles[0] == L.TITLES[0] and titles[1] == L.LISTEN_TITLES[0] and titles[3] == L.LISTEN_TITLES[1]
    assert titles[2].startswith("Rèn luyện") and titles[4].startswith("Vận dụng") and len(titles) == 5
    assert DAY.sessions[1].check == ["G1D47L1"] and DAY.sessions[2].check == [f"G1D47KW7L-{i}" for i in range(1, 11)]
    assert DAY.sessions[3].check == [f"G1D47KW7A-{i}" for i in range(1, 10)] + [f"G1D47KW7T-{i}" for i in range(1, 7)]
    assert DAY.sessions[4].check == ["G1D47M1"]
    assert all(len(t) <= 70 for t in titles)


def test_words_come_from_the_recording():
    assert [v.headword for v in DAY.vocab] == [w for ws in L.S_WORDS for w in ws]
    text = SCRIPT.lower()
    for v in DAY.vocab:
        assert v.headword in text, v.headword
    assert {v.headword: v.pron for v in DAY.vocab} == L.PRON
    assert {v.headword for v in DAY.vocab if v.priority == "recognize"} == set()


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_length(n):
    assert 2.5 <= _minutes(_lecture(n).script) <= 15.5


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_no_template_boilerplate_is_read_out(n):
    script = _lecture(n).script
    for banned in ("0 từ vựng", "Phần một", "Phần hai", "Nghĩa là", "Lời thầy", "Lỗi người Việt hay mắc:", "Mẫu số", "Bạn nhắc lại nhé"):
        assert banned not in script, banned


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_an_english_sentence_is_read_by_one_voice(n):
    lec = _lecture(n)
    runs = lecture_voice.split_runs(lec.script)
    for r in runs:
        if r.lang == lecture_voice.KO:
            assert not re.search(r"[À-ỹĐđ]", r.text), r.text
    lines = [ln for ln in lec.script.split("\n") if ln.strip()]
    for li, group in itertools.groupby(runs, key=lambda r: r.line):
        group = list(group)
        if not re.search(r"[À-ỹĐđ]", lines[li]):
            assert len(group) == 1 and group[0].lang == lecture_voice.KO, lines[li]


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_narration_holds_no_long_english_phrase_and_no_bare_letter(n):
    for say in _says(AUTHORED[n]):
        for r in lecture_voice.split_runs(say):
            if r.lang != lecture_voice.KO:
                continue
            for chunk in r.text.split(","):  # a list of single words is not a phrase
                assert len(chunk.split()) < 3, (say, r.text)
        assert not re.search(r"(?<![\w-])[A-Za-z](?![\w-])", say), say  # no paragraph letter, no model letter


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_no_comma_before_va_in_spoken_vietnamese(n):
    # the Vietnamese Chirp voice garbles a multi-sentence run with ", và" (measured 2026-11-25: 7 of 8 takes nonsense,
    # 0 of 8 without the comma); keep it out of everything the voice reads
    assert ", và " not in _lecture(n).script


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_no_vietnamese_word_is_read_by_the_english_voice(n):
    # a Vietnamese syllable written without marks can be taken for English ("lý do," was read as English "do")
    risky = {"do", "to", "an", "con", "ban", "me", "no", "ca", "la", "mai", "sao", "hay"}
    for r in lecture_voice.split_runs(_lecture(n).script):
        if r.lang == lecture_voice.KO:
            assert r.text.strip(" .,;:!?…").lower() not in risky, r.text


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_inquiry_before_rule(n):
    lec = _lecture(n)
    kinds = [s["kind"] for s in lec.slides]
    assert kinds[0] == "title" and kinds[-1] == "end"
    if n == 1:
        assert kinds[-2] == "recap"
    assert "?" in " ".join(lec.script.split("\n")[:3])
    for i, s in enumerate(lec.slides):
        if s["kind"] != "scene" or "rule" not in (s.get("data") or {}):
            continue
        shows = [ln.show for ln in lec.lines if ln.slide == i and ln.show]
        assert shows.index("rule") >= 2 and shows[-1] == "rule", (s["title"], shows)


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_every_piece_of_a_picture_is_brought_in_by_a_line(n):
    lec = _lecture(n)
    for i, s in enumerate(lec.slides):
        if s["kind"] != "scene":
            continue
        d = s["data"]
        pieces = {k for k in ("quote", "rule") if d.get(k)}
        pieces |= {r["key"] for r in d.get("rows", []) + d.get("panels", [])}
        if s["visual"] == "para_filter":
            pieces |= {"keep", "drop", "sum", "main", "value"}
        shown = {ln.show for ln in lec.lines if ln.slide == i and ln.show}
        assert pieces <= shown, (s["title"], pieces - shown)


def test_gate_only_the_first_sitting_teaches_words():
    assert [s["headword"] for s in _lecture(1).slides if s["kind"] == "word"] == L.S_WORDS[0]
    for n in (2, 4):
        assert not [s for s in _lecture(n).slides if s["kind"] == "word"]


def test_the_new_notes_carry_a_key_the_recording_supports():
    assert len(D.TURNS) == 41 and {sp for sp, _t, _v in D.TURNS} == {"M", "F"}
    for line in ("It's DW30 7YZ", "the 24th of April", "the main reason I came here was to go to the dentist",
                 "parking was so difficult to find", "C-L-A-X-B-Y", "this morning it was late", "in town in the evening",
                 "go to the supermarket", "all the pollution", "it doesn't have any storage"):
        assert line in SCRIPT, line
    key = [q[1] for q in D.QS]
    assert key == ["DW30 7YZ", "24th April", "dentist", "parking", "Claxby", "late", "evening", "supermarket", "pollution", "storage"]
    for q in D.QS:
        assert len(q[2]) == 3 and q[1] not in q[2] and len(q[3]) > 60
    typed = next(s for s in D.SECTIONS if s[1] == "W7L")[-1]
    assert len(typed) == 10
    answers = [line.split("|")[1].strip() for line in typed]
    assert [a.split(";")[0] for a in answers] == key
    for line in typed:  # one word and/or a number: the answer is never written with an article
        for a in line.split("|")[1].split(";"):
            assert not a.strip().lower().startswith(("the ", "a ", "an ")), line


def test_the_choice_items_are_sound():
    for code, n in (("W7A", 9), ("W7T", 6)):
        lines = next(s for s in D.SECTIONS if s[1] == code)[-1]
        assert len(lines) == n
        for line in lines:
            parts = [p.strip() for p in line.split("|")]
            stem, right, wrong, why = parts[0], parts[1], parts[2:-1], parts[-1]
            assert "( )" in stem and right not in wrong and len(wrong) >= 2 and len(why) > 30, line


def test_the_recording_lines_quoted_after_listening_are_in_the_recording():
    low = SCRIPT.lower()
    for s in L.POST:
        for ln in s.get("lines", []):
            if "en" in ln:
                assert ln["en"].rstrip(".").lower() in low, ln["en"]


def test_the_lecture_before_listening_gives_no_answer_away():
    pre = repr(L.PRE).lower()
    for answer in ("dw30", "dentist", "parking", "claxby", "late", "evening", "supermarket", "pollution", "storage"):
        assert answer not in pre, answer


def test_gate_the_listening_method_is_taught():
    says = " ".join(" ".join(_says(lec)) for lec in AUTHORED.values())
    for phrase in ("đọc ghi chú trước", "chữ khác", "một từ", "mạo từ", "đã in sẵn", "nghe hết lượt thoại", "chốt",
                   "nghe lại bao nhiêu lần cũng được", "đọc to câu đúng", "không đếm được", "đánh vần"):
        assert phrase.lower() in says.lower(), phrase


BANNED = ("Sách", "Cambridge", "Destination", "thầy", "Thầy", "Minh", "Trích", "trang 3", "Test 2")


def test_gate_learner_facing_text_names_no_book_and_no_teacher():
    for n in SITTINGS:
        lec = _lecture(n)
        for b in BANNED:
            assert b not in lec.script, (n, b)
            assert b not in repr(lec.slides), (n, b)
    for s in DAY.sessions:
        for b in BANNED:
            assert b not in s.title_vi + s.can_do_vi + (s.use_vi or ""), (s.title_vi, b)
