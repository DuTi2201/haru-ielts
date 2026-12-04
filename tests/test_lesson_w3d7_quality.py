"""Week 3 · Day 7 (build day 37, careful listening, "Working at Milo's Restaurants"): the measurable gates of lesson 44
(docs/QUALITY_LESSON44.md) applied to its four hand-written lectures, the listening method of the course, and the book's key for questions 1-10. Pure tests: no network, no database."""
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
_spec = importlib.util.spec_from_file_location("lecture_w3d7", G1 / "lecture_w3d7.py")
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
import day37 as D  # noqa: E402

BUNDLE = lesson_seed.load_all()
DAY = next(x.seed for x in BUNDLE.lessons if x.seed.slug.startswith("g1-d37-"))
SITTINGS = [1, 2, 3, 5]  # words 1, words 2, prepare and listen, (4 = typed answers), go over the answers
AUTHORED = {1: L.SITTING_1, 2: L.SITTING_2, 3: L.PRE, 5: L.POST}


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


def test_seed_is_sound_and_the_day_sits_in_week_three():
    assert BUNDLE.problems == []
    assert DAY.title == "Tuần 3 · Ngày 7 · Nghe kỹ: Working at Milo's Restaurants" and DAY.topic == "Tuần 3 · Việc làm (Work)"
    assert DAY.sort_order == 137
    titles = [s.title_vi for s in DAY.sessions]
    # the words, prepare and listen, type the answers, then go over the answers
    assert titles[:2] == L.TITLES and titles[2] == L.LISTEN_TITLES[0] and titles[-1] == L.LISTEN_TITLES[1]
    assert titles[3].startswith("Rèn luyện") and len(titles) == 5
    assert DAY.sessions[2].check == ["G1D37L1"] and DAY.sessions[3].check == [f"G1D37KLT-{i}" for i in range(1, 11)]
    assert DAY.sessions[4].check == ["G1D37M1"]
    assert DAY.grammar == []


def test_words_come_from_the_recording_and_the_questions():
    assert [v.headword for v in DAY.vocab] == [w for ws in L.S_WORDS for w in ws]
    text = " ".join(t for _sp, t, _vi in D.TURNS).lower()
    stems = {"vacancy": "vacancies", "requirement": "requirements", "reference": "references", "employee": "employees",
             "responsibility": "responsibilities", "portion": "portions", "procedure": "procedures", "delivery": "deliveries"}
    for v in DAY.vocab:
        assert stems.get(v.headword, v.headword) in text, v.headword
    pos = [v.pos for v in DAY.vocab]
    assert pos.count("V") + pos.count("N") >= 11
    assert {v.headword for v in DAY.vocab if v.priority == "recognize"} == {"straightforward"}
    assert {v.headword: v.pron for v in DAY.vocab} == L.PRON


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
    if n in (1, 2):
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


def test_gate_each_vocabulary_sitting_teaches_its_own_words():
    for n, words in ((1, L.S_WORDS[0]), (2, L.S_WORDS[1])):
        assert [s["headword"] for s in _lecture(n).slides if s["kind"] == "word"] == words
    for n in (3, 5):
        assert not [s for s in _lecture(n).slides if s["kind"] == "word"]


def test_the_script_is_the_book_and_the_questions_carry_the_book_key():
    assert len(D.TURNS) == 41 and {sp for sp, _t, _v in D.TURNS} == {"M", "F"}
    script = " ".join(t for _sp, t, _vi in D.TURNS)
    for line in ("all employees get training", "you can get a discount at any of their restaurants",
                 "the company will pay for you to get a taxi home", "a really high level of service",
                 "you'll need to have a certificate in English", "W-I-V-E-N-H-O-E", "cleaning the equipment",
                 "you'd be getting £9.75", "sorting out all the deliveries", "you do get one Sunday off every four weeks"):
        assert line in script, line
    # the key of the book: training, discount, taxi, service, English, Wivenhoe, equipment, 9.75, deliveries, Sunday
    key = [q[1] for q in D.QS]
    assert key == ["training", "discount", "taxi", "service", "English", "Wivenhoe", "equipment", "9.75", "deliveries", "Sunday"]
    for q in D.QS:
        assert len(q[2]) == 3 and q[1] not in q[2] and len(q[3]) > 60
    typed = D.SECTIONS[0][-1]
    assert len(typed) == 10
    answers = [line.split("|")[1].strip() for line in typed]
    assert [a.split(";")[0] for a in answers] == [k for k in key]
    assert "£9.75" in answers[7].split(";") and "9.75" in answers[7].split(";")
    # each wrong option is a thing the recording really says
    low = script.lower()
    for q in D.QS:
        for w in q[2]:
            if not w[0].isdigit():
                assert w.lower() in low or w.lower().rstrip("s") in low, w
    assert "9.50" in script and "£11.25" in script and "£23,000" in script


def test_gate_the_listening_method_is_taught():
    says = " ".join(" ".join(_says(lec)) for lec in AUTHORED.values())
    for phrase in ("đọc câu hỏi trước", "đoán loại từ", "chép đúng", "số nhiều", "chính tả", "đọc to câu đúng",
                   "nghe hết lượt thoại", "chốt", "nghe lại bao nhiêu lần cũng được", "cách nói khác"):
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
