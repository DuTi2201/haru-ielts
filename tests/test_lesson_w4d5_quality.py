"""Week 4 · Day 5 (build day 45, movement and transport, the vocabulary day): the measurable gates of lesson 44
(docs/QUALITY_LESSON44.md) applied to its three hand-written lectures, plus the class filter ("gold and chaff") of
docs/WEEK4_PLAN.md (day 5) and the voice gates of Week 2. Pure tests: no network, no database."""
import importlib.util
import itertools
import re
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from app.services import lecture_voice, lesson_audio, lesson_seed

G1 = Path(__file__).resolve().parents[1] / "scripts" / "g1"
_spec = importlib.util.spec_from_file_location("lecture_w4d5", G1 / "lecture_w4d5.py")
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)

BUNDLE = lesson_seed.load_all()
DAY = next(x.seed for x in BUNDLE.lessons if x.seed.slug.startswith("g1-d45-"))
SITTINGS = [1, 2, 3]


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


def test_seed_is_sound_and_the_day_sits_in_week_four():
    assert BUNDLE.problems == []
    assert DAY.title == "Tuần 4 · Ngày 5 · Chuyển động và giao thông" and DAY.topic == "Tuần 4 · Giao thông (Transportation)"
    assert DAY.sort_order == 145
    assert [s.title_vi for s in DAY.sessions[:3]] == L.TITLES
    assert all(len(s.check) <= 24 for s in DAY.sessions)
    assert DAY.grammar == []


def test_the_filter_learn_to_use_and_only_recognise():
    core = {"grab", "slip", "wander", "approach", "accelerate", "ascend", "descend", "commute", "destination", "route",
            "migrate", "legroom", "pedestrian", "cargo"}
    recognise = {"creep", "stride"}
    not_taught = {"clamber", "clench", "fumble", "gesture", "punch", "hop", "dash", "skip", "immigrant", "refugee", "jet lag"}
    by = {v.headword: v.priority for v in DAY.vocab}
    assert set(by) == core | recognise and not set(by) & not_taught
    assert {h for h, p in by.items() if p == "recognize"} == recognise
    assert [v.headword for v in DAY.vocab] == [w for ws in L.S_WORDS for w in ws]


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
    for say in _says(L.LECTURES[n - 1]):
        for r in lecture_voice.split_runs(say):
            if r.lang != lecture_voice.KO:
                continue
            for chunk in r.text.split(","):  # a list of single words is not a phrase
                assert len(chunk.split()) < 3, (say, r.text)
        assert not re.search(r"(?<![\w-])[B-HJ-Zb-hj-z](?![\w-])", say), say
        assert ", và " not in say, say
        for sentence in re.split(r"(?<=[.?!:])\s+", say):
            assert not sentence.startswith("Mình "), say


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_inquiry_before_rule_and_practice_after(n):
    lec = _lecture(n)
    kinds = [s["kind"] for s in lec.slides]
    assert kinds[0] == "title" and kinds[-2:] == ["recap", "end"]
    assert "?" in " ".join(lec.script.split("\n")[:3])
    for i, s in enumerate(lec.slides):
        if s["kind"] != "scene" or "rule" not in (s.get("data") or {}):
            continue
        shows = [ln.show for ln in lec.lines if ln.slide == i and ln.show]
        assert shows.index("rule") >= 2 and shows[-1] == "rule", (s["title"], shows)


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_no_vietnamese_word_is_read_by_the_english_voice(n):
    risky = {"do", "to", "an", "con", "ban", "me", "no", "ca", "la", "mai", "sao", "hay"}
    for r in lecture_voice.split_runs(_lecture(n).script):
        if r.lang == lecture_voice.KO:
            assert r.text.strip(" .,;:!?…").lower() not in risky, r.text


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_every_piece_of_a_picture_is_brought_in_by_a_line(n):
    lec = _lecture(n)
    for i, s in enumerate(lec.slides):
        if s["kind"] != "scene":
            continue
        d = s["data"]
        pieces = {k for k in ("quote", "rule") if d.get(k)}
        pieces |= {r["key"] for r in d.get("rows", []) + d.get("panels", [])}
        shown = {ln.show for ln in lec.lines if ln.slide == i and ln.show}
        assert pieces <= shown, (s["title"], pieces - shown)


@pytest.mark.parametrize("n", SITTINGS)
def test_gate_each_sitting_teaches_its_own_words(n):
    lec = _lecture(n)
    assert [s["headword"] for s in lec.slides if s["kind"] == "word"] == L.S_WORDS[n - 1]


def test_gate_the_class_contrasts_are_taught():
    script = "\n".join(_lecture(n).script for n in SITTINGS)
    for sentence in (
        "The thief crept into the room",
        "The new boss strode into the room",
        "Please step this way",
        "Be careful not to slip on the wet floor",
        "The bus skidded on the icy road",
        "He tripped over a cable",
        "The train is now approaching the station",
        "We ascended the mountain",
        "Urban growth accelerated after 2010",
        "Many people commute to and from work by train",
        "Many young people migrate to cities to find work",
        "His grandparents emigrated from Italy",
        "A passer-by called an ambulance",
        "You steer a boat, but you pilot a plane",
        "The van was carrying a load of bricks",
        "A return to Oxford, please",
    ):
        assert sentence in script, sentence
    says = " ".join(" ".join(_says(lec)) for lec in L.LECTURES)
    for phrase in ("nhìn người đi", "Vật lý", "nhại lại", "không cần giới từ", "chỉ cần nhận ra"):
        assert phrase.lower() in says.lower(), phrase


def test_gate_no_exercise_sentence_of_the_book_is_read_out():
    sys.path.insert(0, str(G1))
    import book_items as BK
    script = "\n".join(_lecture(n).script for n in SITTINGS).lower()
    for day, code, *_rest, lines in BK.SECTIONS:
        if day != 45:
            continue
        for ln in lines:
            stem = ln.split(" | ")[0]
            stem = stem.split(": ", 1)[-1] if stem.startswith("Đoạn") else stem
            for part in stem.replace("( ㉠ )", "|").replace("( )", "|").split("|"):
                words = part.strip(" .…,!?").split()
                for i in range(len(words) - 4):
                    chunk = " ".join(words[i:i + 5]).lower()
                    assert chunk not in script, (code, chunk)


def test_gate_the_book_exercises_carry_the_book_key():
    sys.path.insert(0, str(G1))
    import book_items as BK
    sec = {code: lines for day, code, *_rest, lines in BK.SECTIONS if day == 45}
    key = {code: [ln.split(" | ")[1] for ln in lines] for code, lines in sec.items()}
    assert key["W8A1"] == ["grabbed", "fumbled", "clutching", "pointed", "waved", "punched", "gestured;pointed", "clenched", "grasped;grabbed;clutched"]
    assert key["W8A2"] == ["crept", "hop", "jog", "step", "dashed", "crawl", "marched;had marched", "strode;stepped", "leapt;leaped", "skipped"]
    assert key["W8A3"] == ["drifting", "roam", "wandered", "slipped", "slide", "tripped", "skidded"]
    assert key["W8B1"] + key["W8B2"] + key["W8B3"] + key["W8B4"] == [
        "clambered", "ascended", "descend", "gliding", "velocity", "accelerate", "flow", "sinking", "approached",
        "migrates", "float", "route", "bounce", "roll", "rotates"]
    assert key["W8C"] == ["commute", "carriage", "airline", "charter", "destinations", "legroom", "stewards", "jet lag;jetlag;jet-lag"]
    assert key["W8D"] == ["quay", "piers", "pedestrians", "passers-by", "steer", "pilot", "hitchhiker", "hikers", "round trip", "load", "cargo"]
    for lines in sec.values():
        for ln in lines:
            f = [x.strip() for x in ln.split(" | ")]
            assert len(f[-1]) > 20
            assert f[0].count("㉠") <= 1
    ids = {i for s in DAY.sessions for i in s.check}
    assert {f"G1D45KW8D-{k}" for k in range(1, 12)} | {f"G1D45KW8C-{k}" for k in range(1, 9)} <= ids


BANNED = ("Sách", "Destination", "thầy", "Thầy", "Minh", "Trích", "trang 2", "trang 3")


def test_gate_learner_facing_text_names_no_book_and_no_teacher():
    for n in SITTINGS:
        for b in BANNED:
            assert b not in _lecture(n).script, (n, b)
    for v in DAY.vocab:
        for field in (v.meaning_vi, v.note_vi or "", v.example_vi):
            assert not [b for b in BANNED if b in field], (v.headword, field)


def test_gate_every_word_has_a_checked_transcription():
    assert {v.headword: v.pron for v in DAY.vocab} == L.PRON
    assert all(v.note_vi for v in DAY.vocab)
