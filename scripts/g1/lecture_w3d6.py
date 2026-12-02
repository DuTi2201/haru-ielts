"""Week 3 · Day 6 (build day 36): reading "Living with artificial intelligence". Four lectures written by hand
(lesson_audio.build_authored_lecture): two reading-method lectures and two short vocabulary sittings with the words of
the passage. vocab_day() gives the two vocabulary sittings their lecture (reshape); finish() then builds the order of
the day: read actively (title and subtitle, paragraphs 1-2, the example that illustrates; the learner does 3-6), the
words, the question types and the checking (the learner does 7-11), and only then the thirteen questions.

Sources: session 6 of the course, stages 5-6 (docs/WEEK3_PLAN.md, day 6), taught there on another passage and applied
here: the map of the passage (each paragraph summed up) finds the place of an answer in seconds; True / False / Not
Given (here Yes / No / Not Given, the writer's views) checked chunk by chunk, No needing an opposite idea and Not Given a
missing chunk; the trap of a statement that keeps a word of the passage and adds an idea it does not have; the class
counting its wrong answers before going over them. Session 4 (Week 2): keyword chains, skipping examples and details.
The demonstration statements of lecture 2 are written for the lecture and are not the book's questions 20-23.
Week 3's grammar met in the passage: predictions with will, may, might, could; by mid-century.
No teacher, book or page is named on the slides or in the narration.

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-02 (take for granted and set aside put
together from their words' entries).
"""
import re

PRON = {
    "accomplishment": "/əˈkʌmplɪʃmənt/",
    "restriction": "/rɪˈstrɪkʃn/",
    "tackle": "/ˈtækl/",
    "coexistence": "/ˌkəʊɪɡˈzɪstəns/",
    "specify": "/ˈspesɪfaɪ/",
    "align": "/əˈlaɪn/",
    "amplify": "/ˈæmplɪfaɪ/",
    "steer": "/stɪə(r)/",
    "autonomy": "/ɔːˈtɒnəmi/",
    "sacrifice": "/ˈsækrɪfaɪs/",
    "take for granted": "/teɪk fə(r) ˈɡrɑːntɪd/",
    "far-fetched": "/ˌfɑː ˈfetʃt/",
    "input": "/ˈɪnpʊt/",
    "deprive": "/dɪˈpraɪv/",
    "set aside": "/set əˈsaɪd/",
    "self-interest": "/ˌself ˈɪntrəst/",
}

NOTES = {
    "accomplishment": "accomplish là làm được (một việc khó); accomplishment là thành tựu.",
    "restriction": "restrict là giới hạn; restriction là sự giới hạn: restrictions on something.",
    "tackle": "tackle a problem: bắt tay giải quyết một vấn đề khó. Rất hay dùng trong Writing Task 2.",
    "coexistence": "co- là cùng; exist là tồn tại. Chỉ cần nhận ra khi đọc.",
    "specify": "specify something: nêu rõ, cụ thể. Tính từ cùng gốc: specific.",
    "align": "Hay dùng ở bị động: be aligned with something (khớp với, cùng hướng với).",
    "amplify": "Nghĩa gốc: khuếch đại âm thanh (amplifier: cái loa khuếch đại). Nghĩa bóng: làm một điều tăng mạnh hơn.",
    "steer": "Nghĩa gốc: cầm lái. steer somebody in the right direction: dẫn ai đi đúng hướng.",
    "autonomy": "Quyền tự quyết, tự chủ. Tính từ: autonomous.",
    "sacrifice": "sacrifice something (for something): hy sinh, đánh đổi. Cũng là danh từ: make sacrifices.",
    "take for granted": "take something for granted: coi một điều là đương nhiên, không còn để ý tới nó.",
    "far-fetched": "Nghe khó tin, xa vời. Chỉ cần nhận ra khi đọc.",
    "input": "have input into something: có đóng góp vào. Trong máy tính: dữ liệu đầu vào.",
    "deprive": "deprive somebody of something: lấy đi của ai một thứ họ đang có hoặc cần. Danh từ: deprivation.",
    "set aside": "Hai nghĩa: gạt sang một bên (set aside differences); dành riêng ra (set aside some money).",
    "self-interest": "Lợi ích của riêng mình: act out of self-interest.",
}


def segs(text: str) -> list[dict]:
    """'[[keep]]' lights up, '{{drop}}' is struck through; the rest is plain text (as in lecture_w2d6)."""
    out = []
    for m in re.finditer(r"\[\[(.+?)\]\]|\{\{(.+?)\}\}|([^\[{]+)", text):
        if m.group(1):
            out.append({"t": m.group(1), "k": "k"})
        elif m.group(2):
            out.append({"t": m.group(2), "k": "d"})
        else:
            out.append({"t": m.group(3)})
    return out


MARK = {
    "1": ("This has been [[the decade of AI]], with one [[astonishing feat after another]]. {{A chess-playing AI that can defeat not only all "
          "human chess players, but also all previous human-programmed chess machines, after learning the game in just four hours? "
          "That's yesterday's news, what's next?}} True, these prodigious accomplishments are all in [[so-called narrow AI]], where machines "
          "perform [[highly specialised tasks]]. But many experts believe [[this restriction is very temporary]]. [[By mid-century]], we may have "
          "[[artificial general intelligence]] {{(AGI)}} – machines that can achieve [[human-level performance on the full range of tasks]] that we "
          "ourselves can tackle."),
    "2": ("If so, there's little reason to think [[it will stop there]]. Machines will be [[free of many of the physical constraints]] on "
          "human intelligence. {{Our brains run at slow biochemical processing speeds on the power of a light bulb, and their size is "
          "restricted by the dimensions of the human birth canal.}} It is remarkable what they accomplish, [[given these handicaps]]. But "
          "they may be [[as far from the physical limits of thought]] {{as our eyes are from the incredibly powerful Webb Space Telescope}}."),
}

# ============================================================ lecture 1: read actively, paragraphs 1-2, the example that illustrates

TITLE_ROWS = [
    {"key": "t1", "head": "Tiêu đề", "en": "Living with artificial intelligence", "vi": "Chủ đề: sống cùng trí tuệ nhân tạo."},
    {"key": "t2", "head": "Phụ đề", "en": "…but does this mean AI will eventually have to police those values?", "vi": "Một câu hỏi: cả bài sẽ trả lời câu này."},
]
ILLUSTRATE = [
    {"key": "x1", "head": "Câu đứng trước", "en": "the more important it will be to specify its goals with great care", "vi": "Ý chính: phải nêu rõ mục tiêu của AI."},
    {"key": "x2", "head": "Ví dụ", "en": "King Midas … everything he touched turned to gold", "vi": "Một điều ước nói không rõ."},
    {"key": "x3", "head": "Hỏi", "en": "Why does the writer mention…?", "vi": "Ví dụ này minh họa cho câu nào?"},
]
MAP_WAY = [
    {"key": "m1", "head": "Bước 1", "en": "Which paragraph?", "vi": "Câu hỏi gọi tên đoạn nào: mở chuỗi của đoạn đó."},
    {"key": "m2", "head": "Bước 2", "en": "Main idea first", "vi": "Nói ý chính của đoạn trước khi đọc phương án."},
    {"key": "m3", "head": "Bước 3", "en": "Another paragraph?", "vi": "Loại phương án nói ý của một đoạn khác."},
    {"key": "m4", "head": "Bước 4", "en": "Words of the text, new idea?", "vi": "Loại phương án ghép chữ của bài thành một ý bài không có."},
]

READ_1 = [
    {"kind": "title", "hook": "Câu hỏi gọi tên đoạn thứ tư. Bạn tìm thấy đoạn đó trong mấy giây?", "lines": [
        {"say": "Câu hỏi viết: điều người viết nói ở đoạn thứ tư là gì? Bạn cần bao lâu để biết đoạn thứ tư nói về chuyện gì?", "show": "hook"},
        {"say": "Nếu đã tóm tắt từng đoạn từ trước, bạn chỉ cần vài giây. Hôm nay học cách đọc một bài nghị luận về trí tuệ nhân tạo: tóm tắt từng đoạn để có bản đồ của bài, rồi mới làm câu hỏi."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Trước khi đọc", "title": "Tiêu đề và phụ đề",
     "data": {"cols": ["Phần", "Nói gì"], "rows": TITLE_ROWS, "rule": "Phụ đề là một câu hỏi: đọc cả bài để tìm câu trả lời của người viết."}, "lines": [
        {"say": "Đọc tiêu đề trước: sống cùng trí tuệ nhân tạo.", "show": "t1"},
        {"en": "Living with artificial intelligence."},
        {"say": "Phụ đề kết thúc bằng một câu hỏi: liệu rồi trí tuệ nhân tạo có phải canh giữ chính những giá trị của con người không?", "show": "t2"},
        {"say": "Bài nghị luận thường như vậy: phụ đề đặt câu hỏi, cả bài trả lời. Khi đọc, hãy tìm câu trả lời của người viết. Đánh dấu cả những chỗ người viết lo ngại.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "para_filter", "eyebrow": "Đoạn 1 · đoạn thứ nhất", "title": "Thập kỷ của AI",
     "data": {"segs": segs(MARK["1"]), "chain": ["AI feats", "now narrow AI", "limit temporary", "general AI by mid-century?"],
              "main": "AI hiện chỉ giỏi việc chuyên biệt, nhưng giới hạn đó có thể sớm mất đi.",
              "value": "Mở đầu: AI đang đi tới đâu."}, "lines": [
        {"say": "Đoạn thứ nhất. Tô vàng từ khóa: thập kỷ của trí tuệ nhân tạo, hết kỳ công này đến kỳ công khác, hiện mới là trí tuệ nhân tạo hẹp, làm những việc rất chuyên biệt.", "show": "keep"},
        {"say": "Phần bị gạch là ví dụ về máy chơi cờ. Ví dụ chỉ minh họa cho chữ kỳ công; bỏ đi, ý của đoạn không mất.", "show": "drop"},
        {"say": "Câu then chốt của đoạn là câu này."},
        {"en": "But many experts believe this restriction is very temporary.", "vi": "Nhưng nhiều chuyên gia tin rằng giới hạn này chỉ rất tạm thời.", "gap": True},
        {"say": "Để ý từ của ngày năm: tạm thời. Và ngữ pháp của tuần này: đến giữa thế kỷ, chúng ta có thể có trí tuệ nhân tạo làm được mọi việc như người. Người viết dùng may, có thể, chứ không dùng will.", "show": "sum"},
        {"say": "Ý chính: trí tuệ nhân tạo hiện chỉ giỏi việc chuyên biệt, nhưng giới hạn đó có thể sớm mất đi.", "show": "main"},
        {"say": "Giá trị: đoạn này mở đầu, cho biết trí tuệ nhân tạo đang đi tới đâu.", "show": "value"},
    ]},
    {"kind": "scene", "visual": "para_filter", "eyebrow": "Đoạn 2 · đoạn thứ hai", "title": "Bộ não người và giới hạn của nó",
     "data": {"segs": segs(MARK["2"]), "chain": ["won't stop", "machines: no physical limits", "brains: handicaps", "far from limits"],
              "main": "Máy sẽ vượt người vì không bị giới hạn vật lý như bộ não.",
              "value": "Giải thích vì sao máy sẽ còn tiến xa hơn."}, "lines": [
        {"say": "Đoạn thứ hai. Tô vàng: sẽ không dừng ở đó, máy không bị nhiều giới hạn vật lý của trí óc người.", "show": "keep"},
        {"say": "Phần bị gạch là chi tiết về bộ não: chạy chậm, tốn điện bằng một bóng đèn, kích thước có hạn. Người viết tự gom chúng lại bằng một cụm nhắc lại ý vừa nói: những bất lợi này.", "show": "drop"},
        {"say": "Câu cuối là một phép so sánh: bộ não có thể còn xa giới hạn của tư duy như mắt người so với một kính viễn vọng cực mạnh. Không cần biết kính đó là gì, chỉ cần hiểu: còn rất, rất xa.", "show": "sum"},
        {"say": "Ý chính: máy sẽ vượt người, vì không bị giới hạn vật lý như bộ não.", "show": "main"},
        {"say": "Giá trị: đoạn này giải thích vì sao máy sẽ còn tiến xa hơn.", "show": "value"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Ví dụ trong bài", "title": "Ví dụ này minh họa cho câu nào?",
     "data": {"cols": ["Phần", "Trong bài", "Ý"], "rows": ILLUSTRATE, "rule": "Gặp câu hỏi «vì sao người viết nhắc tới…», đọc câu đứng ngay trước ví dụ, rồi câu ngay sau: ví dụ thường minh họa cho một trong hai."}, "lines": [
        {"say": "Đoạn thứ ba có một câu chuyện cổ. Trước khi đọc câu chuyện, đọc câu đứng ngay trước nó: trí tuệ nhân tạo càng mạnh, càng phải nêu rõ mục tiêu của nó thật cẩn thận.", "show": "x1"},
        {"say": "Rồi mới đến câu chuyện: một ông vua ước mọi thứ ông chạm vào đều hóa vàng. Nhưng ông không hề muốn điều ước đó áp dụng cả cho bữa sáng.", "show": "x2"},
        {"say": "Câu hỏi dạng này hỏi ví dụ đó phục vụ ý nào. Thường đó là ý ngay trước ví dụ, đôi khi là ý ngay sau; đọc cả hai rồi chọn.", "show": "x3"},
        {"say": "Gặp câu hỏi vì sao người viết nhắc tới một điều gì, hãy đọc câu đứng ngay trước ví dụ, rồi câu ngay sau. Ví dụ thường minh họa cho một trong hai câu đó.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu hỏi theo đoạn", "title": "Bốn bước với câu hỏi gọi tên đoạn",
     "data": {"cols": ["Bước", "Hỏi", "Làm gì"], "rows": MAP_WAY, "rule": "Ý chính của đoạn có trước, phương án đọc sau. Phương án nào nói ý của đoạn khác, hoặc ghép chữ của bài thành ý mới, thì loại."}, "lines": [
        {"say": "Năm trong sáu câu đầu gọi tên một đoạn; câu còn lại hỏi về một ví dụ trong bài. Bước một: mở chuỗi từ khóa của đúng đoạn đó.", "show": "m1"},
        {"say": "Bước hai: tự nói ý chính của đoạn trước khi đọc các phương án. Đọc phương án trước thì dễ bị dắt mũi.", "show": "m2"},
        {"say": "Bước ba: loại phương án nói ý của một đoạn khác. Bản đồ của bài giúp bạn nhận ra ngay.", "show": "m3"},
        {"say": "Bước bốn: cẩn thận với phương án dùng đúng chữ của bài nhưng ghép thành một ý bài không có. Đó là bẫy hay gặp nhất.", "show": "m4"},
        {"say": "Ý chính của đoạn có trước, phương án đọc sau. Phương án nói ý của đoạn khác, hoặc ghép chữ của bài thành một ý mới, thì loại.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: chuỗi từ khóa cho đoạn 3 đến 6, rồi hai buổi từ của bài.", "lines": [
        {"say": "Hết buổi đọc thứ nhất. Bạn tự viết chuỗi từ khóa cho đoạn thứ ba đến đoạn thứ sáu, rồi học từ của bài ở hai buổi tiếp theo.", "show": "title"},
    ]},
]

# ============================================================ the two vocabulary sittings

FROM_WEEK = [
    {"key": "d1", "head": "feat", "en": "one astonishing feat after another", "vi": "kỳ công, từ của tuần trước"},
    {"key": "d2", "head": "temporary", "en": "this restriction is very temporary", "vi": "tạm thời, từ của ngày năm"},
    {"key": "d3", "head": "may · by", "en": "By mid-century, we may have…", "vi": "dự đoán bằng may, mốc đi với by"},
    {"key": "d4", "head": "accelerate", "en": "progress … could accelerate", "vi": "tăng tốc, từ của tuần trước"},
]
FAMILY = [
    {"key": "f1", "head": "accomplish", "en": "accomplishment", "vi": "làm được → thành tựu"},
    {"key": "f2", "head": "restrict", "en": "restriction", "vi": "giới hạn → sự giới hạn"},
    {"key": "f3", "head": "deprive", "en": "deprivation", "vi": "tước đi → sự thiếu thốn"},
    {"key": "f4", "head": "autonomy", "en": "autonomous", "vi": "sự tự chủ → tự chủ, tự hành"},
]

SITTING_1 = [
    {"kind": "title", "hook": "Máy thông minh hơn người: điều đó đáng mừng hay đáng lo?", "lines": [
        {"say": "Máy thông minh hơn người: điều đó đáng mừng, hay đáng lo?", "show": "hook"},
        {"say": "Tám từ của buổi này đi cùng nửa đầu bài đọc. Ưu tiên động từ và danh từ; một từ chỉ cần nhận ra khi đọc."},
    ]},
    {"kind": "word", "headword": "accomplishment", "lines": [
        {"say": "Thành tựu, việc khó đã làm được. Bài đọc gọi những gì trí tuệ nhân tạo làm được là những thành tựu phi thường."},
    ]},
    {"kind": "word", "headword": "restriction", "lines": [
        {"say": "Sự giới hạn. Trí tuệ nhân tạo hiện chỉ giỏi việc chuyên biệt; nhiều chuyên gia tin giới hạn này chỉ là tạm thời."},
    ]},
    {"kind": "word", "headword": "tackle", "lines": [
        {"say": "Bắt tay giải quyết một việc khó. Từ này rất hợp với bài viết Task 2."},
        {"en": "Governments must tackle unemployment.", "vi": "Các chính phủ phải giải quyết nạn thất nghiệp.", "gap": True},
    ]},
    {"kind": "word", "headword": "coexistence", "lines": [
        {"say": "Sự cùng tồn tại, chung sống. Người viết hỏi: chúng ta có chung sống an toàn được với những cỗ máy như vậy không? Từ này chỉ cần nhận ra."},
    ]},
    {"kind": "word", "headword": "specify", "lines": [
        {"say": "Nêu rõ, xác định cụ thể. Đây là từ then chốt của bài: trí tuệ nhân tạo càng mạnh, càng phải nêu rõ mục tiêu của nó."},
        {"en": "We must specify the machine's goals with great care.", "vi": "Chúng ta phải nêu rõ mục tiêu của nó thật cẩn thận.", "gap": True},
    ]},
    {"kind": "word", "headword": "align", "lines": [
        {"say": "Làm cho khớp, cùng hướng. Hay dùng ở bị động: mục tiêu của máy phải khớp với giá trị của con người."},
    ]},
    {"kind": "word", "headword": "amplify", "lines": [
        {"say": "Nghĩa gốc là khuếch đại âm thanh, như cái loa. Nghĩa bóng: làm cho một điều mạnh hơn. Người viết lo trí tuệ nhân tạo sẽ khuếch đại cả mặt tối của con người."},
    ]},
    {"kind": "word", "headword": "steer", "lines": [
        {"say": "Nghĩa gốc là cầm lái. Nghĩa bóng: dẫn dắt ai đi theo một hướng. Máy có thể dẫn chúng ta đi đúng hướng."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Gặp lại từ của tuần", "title": "Từ và ngữ pháp cũ trong bài đọc",
     "data": {"cols": ["Từ", "Trong bài", "Nghĩa"], "rows": FROM_WEEK, "rule": "Từ và ngữ pháp gặp lại trong một bài đọc thật là bước đưa chúng vào trí nhớ dài hạn."}, "lines": [
        {"say": "Bài đọc này có nhiều thứ bạn đã học. Hết kỳ công này đến kỳ công khác: từ của tuần trước.", "show": "d1"},
        {"say": "Giới hạn này chỉ rất tạm thời: từ của ngày năm.", "show": "d2"},
        {"say": "Đến giữa thế kỷ, chúng ta có thể có trí tuệ nhân tạo như người: dự đoán bằng may. Mốc thời gian đi với by, như ngày bốn.", "show": "d3"},
        {"say": "Tiến bộ có thể tăng tốc: lại một từ của tuần trước.", "show": "d4"},
        {"say": "Gặp lại từ và ngữ pháp trong một bài đọc thật, lần thứ hai, lần thứ ba: đó là cách đưa chúng vào trí nhớ dài hạn.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: tám từ của nửa sau bài đọc.", "lines": [
        {"say": "Hết buổi từ thứ nhất. Buổi sau là tám từ của nửa sau bài đọc: quyền tự chủ, sự đánh đổi và lợi ích riêng.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "Để máy giữ cho ta cư xử tốt, ta sẽ phải mất gì?", "lines": [
        {"say": "Nếu máy giữ cho con người cư xử tốt, con người sẽ phải đánh đổi điều gì?", "show": "hook"},
        {"say": "Tám từ của buổi này đi cùng nửa sau bài đọc."},
    ]},
    {"kind": "word", "headword": "autonomy", "lines": [
        {"say": "Quyền tự chủ, tự quyết. Người viết cho rằng đó là một phần quan trọng làm nên con người."},
    ]},
    {"kind": "word", "headword": "sacrifice", "lines": [
        {"say": "Hy sinh, đánh đổi. Giao mình cho những cỗ máy dẫn đường về đạo đức, chúng ta có thể đánh đổi chính quyền tự chủ của mình."},
    ]},
    {"kind": "word", "headword": "take for granted", "lines": [
        {"say": "Coi một điều là đương nhiên, không còn để ý tới nó. Như nước sạch hay điện: chỉ khi mất đi ta mới nhận ra."},
        {"en": "We often take clean water for granted.", "vi": "Chúng ta thường coi nước sạch là điều đương nhiên.", "gap": True},
    ]},
    {"kind": "word", "headword": "far-fetched", "lines": [
        {"say": "Nghe khó tin, xa vời. Người viết thừa nhận những lo ngại này nghe có vẻ xa vời, nhưng chúng đã bắt đầu xảy ra. Từ này chỉ cần nhận ra."},
    ]},
    {"kind": "word", "headword": "input", "lines": [
        {"say": "Sự đóng góp. Trí tuệ nhân tạo đã có một phần đóng góp vào việc phân bổ nguồn lực của hệ thống chăm sóc sức khỏe công của Anh."},
    ]},
    {"kind": "word", "headword": "deprive", "lines": [
        {"say": "Lấy mất của ai một thứ họ đang có hoặc cần. Cấu trúc đi kèm có giới từ of."},
        {"en": "Long working hours deprive people of sleep.", "vi": "Làm việc quá nhiều giờ khiến người ta thiếu ngủ.", "gap": True},
    ]},
    {"kind": "word", "headword": "set aside", "lines": [
        {"say": "Gạt sang một bên. Muốn máy hành động vì con người, ta cần tinh thần hợp tác và sẵn lòng gạt lợi ích riêng sang một bên."},
    ]},
    {"kind": "word", "headword": "self-interest", "lines": [
        {"say": "Lợi ích của riêng mình. Ngược với tinh thần hợp tác."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Một họ từ", "title": "Biết một từ, đoán được từ cùng họ",
     "data": {"cols": ["Gốc", "Cùng họ", "Nghĩa"], "rows": FAMILY, "rule": "Học từ thì học cả từ loại: biết một dạng, bạn nhận ra các dạng khác khi đọc."}, "lines": [
        {"say": "Bốn từ của hôm nay có họ hàng. Từ làm được ra thành tựu.", "show": "f1"},
        {"say": "Giới hạn, thành sự giới hạn.", "show": "f2"},
        {"say": "Tước đi, thành sự thiếu thốn: thiếu ngủ, thiếu thốn vật chất.", "show": "f3"},
        {"say": "Quyền tự chủ, thành tính từ: tự chủ, tự hành, như xe tự lái.", "show": "f4"},
        {"say": "Học từ thì học cả từ loại. Biết một dạng, bạn nhận ra các dạng khác khi đọc.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: cách kiểm Yes, No, Not Given và điền tóm tắt.", "lines": [
        {"say": "Hết buổi từ thứ hai. Buổi sau học cách kiểm câu Yes, No, Not Given theo từng cụm. Buổi đó cũng dạy cách điền tóm tắt bằng danh sách cụm.", "show": "title"},
    ]},
]

# ============================================================ lecture 2: the question types and the checking

YNNG_RULE = [
    {"key": "y1", "head": "YES", "en": "every chunk matches", "vi": "Mọi cụm đều có trong bài, nói cùng ý."},
    {"key": "y2", "head": "NO", "en": "one chunk says the opposite", "vi": "Có ít nhất một cụm bài nói ngược lại."},
    {"key": "y3", "head": "NOT GIVEN", "en": "one chunk is missing", "vi": "Có một cụm, hoặc mối liên hệ giữa các cụm, bài không nói tới."},
]
DEMO = [
    {"key": "s1", "head": "YES", "en": "AI already plays a part | in the UK health service.", "vi": "Đoạn 9: AI already has some input into … our NHS."},
    {"key": "s2", "head": "NO", "en": "Losing the freedom to behave badly | is always bad.", "vi": "Đoạn 8: isn't always a bad thing."},
    {"key": "s3", "head": "NOT GIVEN", "en": "AI already plays a part in the NHS | and patients prefer it to doctors.", "vi": "Bài không nói bệnh nhân thích gì."},
]
GAPS = [
    {"key": "g1", "head": "the way ( ) are allocated", "en": "plural noun", "vi": "Danh từ số nhiều, là thứ được phân bổ."},
    {"key": "g2", "head": "certain ( ) not having…", "en": "plural noun · people", "vi": "Danh từ số nhiều chỉ người."},
    {"key": "g3", "head": "their level of ( )", "en": "usually uncountable · what they have now", "vi": "Thường là danh từ không đếm được; chọn bằng ý."},
]
CERTAIN = [
    {"key": "c1", "head": "will · tự tin", "en": "the more important it will be to specify its goals", "vi": "Dự đoán chắc chắn."},
    {"key": "c2", "head": "may · có thể", "en": "By mid-century, we may have artificial general intelligence.", "vi": "Chỉ là khả năng."},
    {"key": "c3", "head": "could · có thể", "en": "Progress towards these limits could accelerate.", "vi": "Một khả năng, kèm điều kiện."},
]
COUNT = [
    {"key": "k1", "head": "Sai câu theo đoạn", "en": "map", "vi": "Chưa tóm tắt đúng đoạn đó: làm lại chuỗi."},
    {"key": "k2", "head": "Sai Yes, No, Not Given", "en": "chunks", "vi": "Bỏ sót một cụm: chia lại và đối chiếu."},
    {"key": "k3", "head": "Sai tóm tắt", "en": "word type", "vi": "Chưa nhìn loại từ quanh chỗ trống."},
]

READ_2 = [
    {"kind": "title", "hook": "Câu nhận định dùng đúng chữ trong bài. Đáp án là Yes chăng?", "lines": [
        {"say": "Câu nhận định dùng đúng mấy chữ có trong bài đọc. Vậy đáp án chắc là Yes? Chưa chắc. Đây là cái bẫy hay gặp nhất của dạng bài này.", "show": "hook"},
        {"say": "Buổi này học cách kiểm câu Yes, No, Not Given theo từng cụm, cách điền tóm tắt bằng danh sách cụm. Cuối buổi là cách tự chữa sau khi làm."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Yes, No, Not Given", "title": "Chia câu thành cụm, đối chiếu từng cụm",
     "data": {"cols": ["Đáp án", "Khi nào", "Nghĩa"], "rows": YNNG_RULE, "rule": "NO phải có ý ngược trong bài. NOT GIVEN là có một cụm bài không nói tới. Không có ý ngược thì không chọn NO."}, "lines": [
        {"say": "Dạng bài này hỏi ý của người viết. Đầu tiên, chia câu nhận định thành ba, bốn cụm nhỏ, rồi đối chiếu từng cụm với bài. Mọi cụm đều khớp: Yes.", "show": "y1"},
        {"say": "Có một cụm bị bài nói ngược lại: No.", "show": "y2"},
        {"say": "Có một cụm bài hoàn toàn không nhắc tới: Not Given.", "show": "y3"},
        {"say": "Muốn chọn đáp án No, bài bắt buộc phải có một ý ngược. Not Given là thiếu một cụm. Tìm mãi không thấy ý ngược, đừng chọn đáp án No.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Thử ba câu", "title": "Ba câu nhận định, ba đáp án",
     "data": {"cols": ["Đáp án", "Câu nhận định", "Trong bài"], "rows": DEMO, "rule": "Câu giữ đúng chữ của bài rồi ghép thêm một ý bài không có: NOT GIVEN."}, "lines": [
        {"say": "Thử ba câu tự đặt, không phải câu của đề. Câu một có hai cụm: trí tuệ nhân tạo đã có một vai trò, trong hệ thống chăm sóc sức khỏe công của Anh. Đoạn chín nói trí tuệ nhân tạo đã có phần đóng góp vào ngành chăm sóc sức khỏe Anh. Cả hai cụm khớp: Yes.", "show": "s1"},
        {"say": "Câu hai: mất quyền cư xử tệ lúc nào cũng là điều xấu. Đoạn tám nói không phải lúc nào cũng xấu. Một cụm bị nói ngược: No.", "show": "s2"},
        {"say": "Câu ba giữ nguyên chữ của câu một, rồi ghép thêm: và bệnh nhân thích nó hơn bác sĩ. Bài không hề nói bệnh nhân thích gì. Thiếu một cụm: Not Given.", "show": "s3"},
        {"say": "Đó là cái bẫy ở đầu buổi: câu giữ đúng chữ của bài, rồi ghép thêm một ý bài không có. Đáp án là Not Given.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Điền tóm tắt", "title": "Nhìn chữ quanh chỗ trống trước",
     "data": {"cols": ["Quanh chỗ trống", "Cần gì", "Nghĩa"], "rows": GAPS, "rule": "Trước khi đọc danh sách, đoán loại từ: số nhiều hay không đếm được, người hay vật. Loại từ gạch bớt vài cụm; cụm còn lại chọn bằng ý."}, "lines": [
        {"say": "Bài tóm tắt có ba chỗ trống, chọn trong một danh sách sáu cụm. Đừng đọc danh sách ngay. Chỗ trống thứ nhất đứng trước động từ số nhiều ở bị động: cần một danh từ số nhiều, là thứ được phân bổ.", "show": "g1"},
        {"say": "Chỗ trống thứ hai đứng sau certain. Người được nhắc tới là những ai không còn giữ được một điều gì đó: cần danh từ số nhiều chỉ người.", "show": "g2"},
        {"say": "Chỗ trống thứ ba đứng sau level of: thường là một danh từ không đếm được, chỉ thứ họ đang có. Ngữ pháp chưa loại hết, nên phải chọn bằng ý của đoạn.", "show": "g3"},
        {"say": "Trước khi đọc danh sách, đoán loại từ cần điền. Loại từ giúp gạch bớt vài cụm; những cụm còn lại, bạn chọn bằng ý của đoạn.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Ngữ pháp trong bài", "title": "Người viết chắc đến đâu?",
     "data": {"cols": ["Từ", "Câu trong bài", "Mức chắc chắn"], "rows": CERTAIN, "rule": "Will là dự đoán chắc chắn; may, might, could là có thể. Câu hỏi về ý người viết luôn để ý mức chắc chắn này."}, "lines": [
        {"say": "Bài này dự đoán rất nhiều, đúng ngữ pháp của tuần này. Khi người viết dùng will, đó là một dự đoán chắc chắn: máy càng mạnh, càng phải nêu rõ mục tiêu.", "show": "c1"},
        {"en": "The more powerful AI becomes, the more important it will be to specify its goals.", "vi": "Trí tuệ nhân tạo càng mạnh, việc nêu rõ mục tiêu của nó càng quan trọng.", "gap": True},
        {"say": "Khi dùng may, đó chỉ là một khả năng.", "show": "c2"},
        {"en": "By mid-century, we may have artificial general intelligence.", "vi": "Đến giữa thế kỷ, có thể chúng ta sẽ có trí tuệ nhân tạo tổng quát.", "gap": True},
        {"say": "Could cũng là có thể, ở đây kèm một điều kiện: khi máy giỏi hơn người trong việc thiết kế máy.", "show": "c3"},
        {"en": "Progress towards these limits could accelerate.", "vi": "Tiến bộ hướng tới những giới hạn này có thể tăng tốc.", "gap": True},
        {"say": "Will là dự đoán chắc chắn; may, might, could là có thể. Một câu nhận định nói chắc chắn, trong khi người viết chỉ nói có thể, thì chưa khớp ý người viết.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Sau khi làm", "title": "Đếm câu sai, tìm bước hỏng",
     "data": {"cols": ["Sai ở đâu", "Bước", "Làm lại gì"], "rows": COUNT, "rule": "Đếm câu sai, rồi tìm đúng bước đã làm hỏng. Chữa đúng chỗ khó, không chữa tràn lan."}, "lines": [
        {"say": "Làm xong mười ba câu, đếm số câu sai trước khi đọc lời giải. Sai câu hỏi theo đoạn: thường là chưa tóm tắt đúng đoạn đó.", "show": "k1"},
        {"say": "Sai câu Yes, No, Not Given: thường là bỏ sót một cụm. Chia lại câu và đối chiếu từng cụm.", "show": "k2"},
        {"say": "Sai câu tóm tắt: thường là chưa nhìn loại từ quanh chỗ trống.", "show": "k3"},
        {"say": "Đếm câu sai, rồi tìm đúng bước đã làm hỏng. Chữa đúng chỗ khó, không chữa tràn lan.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: chuỗi từ khóa cho đoạn 7 đến 11, rồi mới làm 13 câu hỏi.", "lines": [
        {"say": "Hết phần giảng. Bạn tự viết chuỗi cho đoạn thứ bảy đến đoạn cuối, rồi một câu trả lời câu hỏi của phụ đề. Sau đó mới làm mười ba câu hỏi, rồi đếm câu sai và chữa đúng chỗ khó.", "show": "title"},
    ]},
]

S_WORDS = [
    ["accomplishment", "restriction", "tackle", "coexistence", "specify", "align", "amplify", "steer"],
    ["autonomy", "sacrifice", "take for granted", "far-fetched", "input", "deprive", "set aside", "self-interest"],
]
TITLES = ["Từ của bài · đoạn 1 đến 5", "Từ của bài · đoạn 6 đến 11"]
LECTURES = [SITTING_1, SITTING_2]
READ_TITLES = ["Đọc chủ động · bản đồ của bài, đoạn 1 và 2", "Đọc chủ động · Yes, No, Not Given và điền tóm tắt"]
RUBRIC = None


def reshape(sessions: list[dict]) -> list[dict]:
    """The two vocabulary sittings get their lecture and title; every other sitting is kept as built."""
    for i, lecture in enumerate(LECTURES):
        ses = sessions[i]
        words = [s["headword"] for s in lecture if s.get("kind") == "word"]
        assert words == S_WORDS[i], (i, words)
        assert sorted(words) == sorted(ses["vocab"]), (i, set(words) ^ set(ses["vocab"]))
        ses["lecture"] = lecture
        ses["title_vi"] = TITLES[i]
    return sessions


CHAIN_FRAME = ["Đọc lại đoạn trong bài đọc (mở ở phần câu hỏi, chưa cần làm câu hỏi).",
               "Tô từ khóa của từng câu, bỏ ví dụ và chi tiết.",
               "Nối những chữ còn lại bằng mũi tên, rồi nói ý chính của đoạn trong một câu."]
CHAIN_CHECK = ["Mỗi đoạn có một chuỗi, mỗi mắt xích chỉ hai đến bốn chữ.", "Không còn ví dụ, tên riêng, con số trong chuỗi.",
               "Chuỗi đọc lên vẫn kể được lập luận của đoạn."]


def finish(sessions: list[dict], bank: dict[str, list[dict]]) -> list[dict]:
    """The order of the day: read actively (title, paragraphs 1-2, then the learner's 3-6), the words, the question
    types and the checking (then the learner's 7-11), and the questions last."""
    mine = next(s for s in sessions if s["title_vi"].startswith("Vận dụng"))
    m1, m2 = mine["check"]
    for w in bank["writing"]:
        if w["id"] in (m1, m2):
            w["framework_vi"] = CHAIN_FRAME
            w["checklist_vi"] = CHAIN_CHECK
            w["instruction_vi"] = w["instruction_vi"].split(" Gõ bằng")[0] + " Gõ bằng bàn phím tiếng Anh. Viết theo ý hiểu của bạn; bài mẫu chỉ để so sau khi viết."
            w["title_vi"] = "Chuỗi từ khóa · Ngày 6"
            w["limits"] = {"min": 10, "max": 90}
            w["model_note_vi"] = "Chuỗi mẫu chỉ là một cách tóm; chuỗi của bạn khác chữ vẫn đúng nếu giữ được ý chính."
    read1 = {"title_vi": READ_TITLES[0], "lecture": READ_1, "check": [m1],
             "can_do_vi": "Sau buổi này bạn tóm tắt được mỗi đoạn thành chuỗi từ khóa, dùng bản đồ đó để trả lời câu hỏi theo đoạn, biết ví dụ trong bài minh họa cho ý nào.",
             "use_vi": "Hiểu từng đoạn trước rồi mới làm câu hỏi: câu hỏi gọi tên đoạn nào thì mở ngay chuỗi của đoạn đó."}
    read2 = {"title_vi": READ_TITLES[1], "lecture": READ_2, "check": [m2],
             "can_do_vi": "Sau buổi này bạn kiểm được câu Yes, No, Not Given theo từng cụm, đoán loại từ trước khi điền tóm tắt, tự tìm bước đã làm hỏng khi chữa bài.",
             "use_vi": "Hai dạng câu hỏi này hay đánh lừa người đọc bằng chính chữ của bài; đối chiếu từng cụm mới tránh được bẫy."}
    vocab = [s for s in sessions if s.get("lecture") in LECTURES]
    rest = [s for s in sessions if s is not mine and s not in vocab]
    for s in rest:
        if s["title_vi"].startswith("Đọc"):
            s["can_do_vi"] = "Sau buổi này bạn trả lời được câu hỏi bằng việc hiểu bài và giải thích được vì sao mỗi đáp án đúng."
    sessions[:] = [read1, *vocab, read2, *rest]
    for s in sessions:
        assert len(s["title_vi"]) <= 70, s["title_vi"]
    return sessions
