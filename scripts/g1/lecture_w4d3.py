"""Week 4 · Day 3 (build day 43): no article. Two lectures written by hand (lesson_audio.build_authored_lecture) and the
day's sittings reshaped around them. Same format as lecture_w4d1.py.

Sources: session 7 of the course, stages 4-5 (docs/WEEK4_PLAN.md, Day 3): abstract nouns in general take no article (love,
happiness, education); one word in three senses (education is important / an education / the education she received);
an abstract noun that is specified takes the ("I have so much love for him" / "the love I have for him"); materials too
small or too many to count (rice, sand, dust, coffee as powder), counted with a unit (a grain of rice, a grain of sand);
countable nouns understood as a concept or a purpose take no article (go to school, go to hospital, go to college) against
the building or the event (a school, the school); the three steps to choose an article (the teacher's summary of the session).
Destination B2 p. 42 (Travel, zero article: on foot, go home, go by bus) is added because the week is about transport.
Corrections made before use (docs/WEEK4_PLAN.md, last section): "a hair" is right for one strand; "a speck of dust" rather
than "a grain of dust"; "Vegetable can be a great source of nutrition" and "multiple educations" are not used;
"The love for him" becomes "the love I have for him"; coffee is uncountable as a substance, "two coffees" for two cups.
The day's book items (A 2, 5, 8, 9; B 3, 9) are not read out: no cricket, prison, chemistry, listening to music, being out
of coffee or sleeping at night in the lectures.

Narration: the article the is called "mạo từ đờ" when the Vietnamese voice reads it on its own (it read "thể" for the).

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-05.
"""

PRON = {
    "traffic": "/ˈtræfɪk/",
    "luggage": "/ˈlʌɡɪdʒ/",
    "fuel": "/ˈfjuːəl/",
    "congestion": "/kənˈdʒestʃən/",
    "petrol": "/ˈpetrəl/",
    "cycle": "/ˈsaɪkl/",
    "emit": "/iˈmɪt/",
    "pollute": "/pəˈluːt/",
    "invest": "/ɪnˈvest/",
    "reduce": "/rɪˈdjuːs/",
}

NOTES = {
    "traffic": "Không đếm được: heavy traffic, a lot of traffic; không viết a traffic, traffics.",
    "luggage": "Không đếm được: a piece of luggage, two pieces of luggage. Từ gần nghĩa kiểu Mỹ: baggage.",
    "fuel": "Thường không đếm được khi nói chung: fuel prices. Các loại nhiên liệu: fossil fuels (đếm được).",
    "congestion": "traffic congestion: ùn tắc giao thông. Không đếm được.",
    "petrol": "Kiểu Anh: petrol; kiểu Mỹ: gas. Không đếm được.",
    "cycle": "cycle to work: đạp xe đi làm. Danh từ: cycling (việc đạp xe), cyclist (người đạp xe).",
    "emit": "emit gas / carbon dioxide / light. Danh từ: emissions (khí thải, thường dùng số nhiều).",
    "pollute": "pollute the air / water. Danh từ: pollution (không đếm được).",
    "invest": "invest in something: đầu tư vào. Danh từ: investment.",
    "reduce": "reduce traffic / pollution / costs. Danh từ: reduction.",
}

S1_WORDS = ["traffic", "luggage", "fuel", "congestion", "petrol"]
S2_WORDS = ["cycle", "emit", "pollute", "invest", "reduce"]

THREE_SENSES = [
    {"key": "e1", "head": "Khái niệm chung", "en": "Education is important.", "vi": "Giáo dục nói chung: không mạo từ."},
    {"key": "e2", "head": "Một nền, một quá trình", "en": "She had a good education.", "vi": "Việc học của một người: a."},
    {"key": "e3", "head": "Đã xác định", "en": "The education she received was excellent.", "vi": "Việc học của cô ấy: the."},
]

ABSTRACT = [
    {"key": "m1", "icon": "star", "head": "Nói chung", "en": "Music helps me relax.", "vi": "Âm nhạc nói chung."},
    {"key": "m2", "icon": "monitor", "head": "Đã xác định", "en": "The music in this film is beautiful.", "vi": "Nhạc của bộ phim này."},
    {"key": "m3", "icon": "discuss", "head": "Tình cảm đã xác định", "en": "The love I have for my family is very strong.", "vi": "Tình yêu dành cho gia đình mình."},
]

MATERIAL = [
    {"key": "r1", "head": "Hạt nhỏ, dạng bột", "en": "We need some rice. There was sand everywhere.", "vi": "Không a, không thêm s."},
    {"key": "r2", "head": "Muốn đếm thì mượn đơn vị", "en": "a grain of rice, a speck of dust, a cup of coffee", "vi": "Một hạt, một hạt bụi, một cốc."},
    {"key": "r3", "head": "Hành lý, giao thông", "en": "I only have one piece of luggage.", "vi": "luggage, traffic cũng không đếm được."},
    {"key": "r4", "head": "hair có hai nghĩa", "en": "Her hair is long. There's a hair in my soup.", "vi": "Cả mái tóc / một sợi tóc."},
]

PURPOSE = [
    {"key": "p1", "icon": "book", "head": "Đi học", "en": "Children start school at the age of six.", "vi": "Là học sinh: không mạo từ."},
    {"key": "p2", "icon": "user_icon", "head": "Đến ngôi trường", "en": "I went to the school to see the head teacher.", "vi": "Là khách: the school."},
    {"key": "p3", "icon": "plus_heart", "head": "Đi chữa bệnh", "en": "She went to hospital after the accident.", "vi": "Là bệnh nhân, kiểu Anh: không mạo từ."},
    {"key": "p4", "icon": "car", "head": "Đi lại", "en": "I go to work by bus.", "vi": "go home, on foot, by train: không mạo từ."},
]

STEPS = [
    {"key": "s1", "head": "Bước 1", "en": "Traffic is a big problem in big cities.", "vi": "Nhóm không mạo từ, dùng theo nghĩa chung? Có: không mạo từ."},
    {"key": "s2", "head": "Bước 2", "en": "The traffic on our street is getting worse.", "vi": "Đã xác định? Có: the."},
    {"key": "s3", "head": "Bước 3 · nói chung", "en": "Cars cause pollution.", "vi": "Chưa xác định, nói chung: số nhiều."},
    {"key": "s4", "head": "Bước 3 · một cái", "en": "I bought a car last year.", "vi": "Một cái, nhắc lần đầu: a / an."},
]

ANSWER = [
    {"key": "q1", "role": "Trả lời thẳng", "tense": "không mạo từ", "en": "Yes, I think cities should invest more in public transport.", "vi": "Có, tôi nghĩ thành phố nên đầu tư nhiều hơn vào giao thông công cộng."},
    {"key": "q2", "role": "Khái niệm chung", "tense": "không mạo từ", "en": "Traffic is a serious problem, and cars pollute the air.", "vi": "Giao thông là vấn đề nghiêm trọng, và ô tô làm ô nhiễm không khí."},
    {"key": "q3", "role": "Nói chung", "tense": "số nhiều", "en": "Buses reduce congestion, and many people go to work by bus.", "vi": "Xe buýt giảm ùn tắc, và nhiều người đi làm bằng xe buýt."},
    {"key": "q4", "role": "Đã xác định", "tense": "the", "en": "In my city, the buses are old and slow.", "vi": "Ở thành phố tôi, xe buýt cũ và chậm."},
]

SITTING_1 = [
    {"kind": "title", "hook": "Education is important hay The education is important?", "lines": [
        {"say": "Bạn mở đầu bài viết: giáo dục là điều quan trọng. Có cần đờ trước chữ giáo dục không?", "show": "hook"},
        {"say": "Buổi này học khi nào không dùng mạo từ nào cả: với khái niệm nói chung, rồi với chất liệu và đồ dạng hạt."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Bản chất", "title": "Một từ, ba nghĩa",
     "data": {"cols": ["Nghĩa", "Câu", "Mạo từ"], "rows": THREE_SENSES,
              "rule": "Khái niệm nói chung: không mạo từ. Một nền, một quá trình: a. Đã xác định: the."}, "lines": [
        {"say": "Thử với chữ giáo dục. Nghĩa thứ nhất: giáo dục nói chung, một khái niệm. Không có mạo từ nào cả.", "show": "e1"},
        {"en": "Education is important.", "vi": "Giáo dục là điều quan trọng.", "gap": True},
        {"say": "Nghĩa thứ hai: việc học hành của một người, như một nền tảng người đó có được. Lúc này dùng với mạo từ ây, thường kèm một tính từ, nhưng không có số nhiều.", "show": "e2"},
        {"en": "She had a good education.", "vi": "Cô ấy được học hành tử tế.", "gap": True},
        {"say": "Nghĩa thứ ba: việc học của chính cô ấy, đã được xác định bằng cụm phía sau. Dùng đờ.", "show": "e3"},
        {"en": "The education she received was excellent.", "vi": "Nền giáo dục cô ấy được hưởng rất tốt.", "gap": True},
        {"say": "Cùng một từ, ba cách dùng. Khái niệm nói chung thì không có mạo từ. Mở đầu bài viết bằng chữ giáo dục nói chung, không viết đờ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Ranh giới", "title": "Trừu tượng mà đã xác định thì dùng the",
     "data": {"rows": ABSTRACT, "rule": "Danh từ trừu tượng nói chung: không mạo từ. Đã xác định bằng ngữ cảnh hay cụm phía sau: the."}, "lines": [
        {"say": "Âm nhạc nói chung giúp bạn thư giãn: không có mạo từ.", "show": "m1"},
        {"en": "Music helps me relax.", "vi": "Âm nhạc giúp tôi thư giãn.", "gap": True},
        {"say": "Nhạc của một bộ phim cụ thể thì đã được xác định: dùng đờ.", "show": "m2"},
        {"en": "The music in this film is beautiful.", "vi": "Nhạc trong bộ phim này rất hay.", "gap": True},
        {"say": "Tình cảm cũng vậy. Tình yêu nói chung không có mạo từ; tình yêu dành riêng cho gia đình mình thì đã xác định.", "show": "m3"},
        {"en": "The love I have for my family is very strong.", "vi": "Tình yêu tôi dành cho gia đình rất lớn.", "gap": True},
        {"say": "Môn học và môn thể thao cũng là khái niệm, nên không có mạo từ: giỏi toán, thích bóng đá. Danh từ trừu tượng nói chung không có mạo từ; đã xác định thì dùng đờ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Chất liệu", "title": "Quá nhỏ, quá nhiều để đếm",
     "data": {"cols": ["Nhóm", "Ví dụ", "Ghi nhớ"], "rows": MATERIAL,
              "rule": "Hạt nhỏ, dạng bột, hành lý, giao thông: không a, không s. Muốn đếm thì mượn đơn vị: a grain of, a piece of, a cup of."}, "lines": [
        {"say": "Gạo, cát, bụi: sờ được, nhưng quá nhỏ và quá nhiều, nên người bản xứ không đếm trực tiếp. Không có mạo từ ây, không thêm đuôi ét.", "show": "r1"},
        {"en": "We need some rice. There was sand everywhere.", "vi": "Chúng ta cần ít gạo. Cát ở khắp nơi.", "gap": True},
        {"say": "Muốn đếm, hãy mượn một đơn vị: một hạt gạo, một hạt bụi, một cốc cà phê.", "show": "r2"},
        {"en": "a grain of rice, a speck of dust, a cup of coffee"},
        {"say": "Chủ đề giao thông có hai từ như vậy: hành lý và giao thông. Một kiện hành lý phải nói qua một đơn vị.", "show": "r3"},
        {"en": "I only have one piece of luggage.", "vi": "Tôi chỉ có một kiện hành lý.", "gap": True},
        {"say": "Riêng chữ tóc có hai nghĩa. Cả mái tóc thì không đếm được. Một sợi tóc rơi vào bát canh thì đếm được, dùng mạo từ ây.", "show": "r4"},
        {"en": "Her hair is long. There's a hair in my soup.", "vi": "Tóc cô ấy dài. Có một sợi tóc trong bát canh của tôi.", "gap": True},
        {"say": "Hạt nhỏ, dạng bột, hành lý, giao thông: không có mạo từ ây, không thêm đuôi ét. Muốn đếm thì mượn đơn vị.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "traffic", "lines": [{"say": "Năm danh từ của buổi này đều dùng không đếm được trong câu ví dụ. Từ thứ nhất: giao thông, xe cộ trên đường."}]},
    {"kind": "word", "headword": "luggage", "lines": [{"say": "Từ thứ hai: hành lý. Câu ví dụ đếm bằng đơn vị một kiện."}]},
    {"kind": "word", "headword": "fuel", "lines": [{"say": "Từ thứ ba: nhiên liệu."}]},
    {"kind": "word", "headword": "congestion", "lines": [{"say": "Từ thứ tư: sự ùn tắc. Câu ví dụ đứng đầu câu, không có mạo từ."}]},
    {"kind": "word", "headword": "petrol", "lines": [{"say": "Từ cuối: xăng, cách gọi của người Anh."}]},
    {"kind": "recap", "lines": [
        {"say": "Giáo dục nói chung: không có đờ. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ của buổi này, rồi làm bài.", "lines": [
        {"say": "Hết buổi một. Bạn học các thẻ và từ trong app, rồi làm bài. Buổi hai học nơi chốn theo mục đích, rồi ba bước chọn mạo từ.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "go to school hay go to the school: khác nhau thế nào?", "lines": [
        {"say": "Trường học đếm được, vậy mà khi nói đi học, người ta không dùng mạo từ trước school. Nhưng có lúc lại dùng đờ. Khác nhau ở đâu?", "show": "hook"},
        {"say": "Buổi này học nơi chốn theo mục đích, rồi ba bước để chọn mạo từ cho bất kỳ danh từ nào."},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Mục đích", "title": "Đi học hay đến ngôi trường?",
     "data": {"rows": PURPOSE, "rule": "Nói về mục đích (đi học, đi chữa bệnh, đi làm) và các cụm đi lại cố định: không mạo từ. Nói về tòa nhà, với tư cách khách: the."}, "lines": [
        {"say": "Trẻ em bắt đầu đi học: đây là khái niệm đi học, không phải đến một ngôi trường nào. Không có mạo từ.", "show": "p1"},
        {"en": "Children start school at the age of six.", "vi": "Trẻ em bắt đầu đi học từ năm sáu tuổi.", "gap": True},
        {"say": "Phụ huynh đến trường để gặp hiệu trưởng: lúc này là đến một tòa nhà, với tư cách khách. Dùng đờ.", "show": "p2"},
        {"en": "I went to the school to see the head teacher.", "vi": "Tôi đến trường để gặp hiệu trưởng.", "gap": True},
        {"say": "Bệnh viện cũng vậy. Vào viện để chữa bệnh, người Anh không dùng mạo từ; người Mỹ thường dùng đờ. Đến bệnh viện thăm người ốm thì dùng đờ.", "show": "p3"},
        {"en": "She went to hospital after the accident.", "vi": "Cô ấy phải vào viện sau vụ tai nạn.", "gap": True},
        {"say": "Chủ đề của tuần là đi lại. Đi làm cũng nói về mục đích. Về nhà, đi bộ, đi bằng xe buýt là các cụm cố định. Tất cả đều không có mạo từ.", "show": "p4"},
        {"en": "I go to work by bus.", "vi": "Tôi đi làm bằng xe buýt.", "gap": True},
        {"en": "We usually go home on foot.", "vi": "Chúng tôi thường đi bộ về nhà.", "gap": True, "recap": False},
        {"say": "Nói về mục đích thì không có mạo từ. Nói về tòa nhà, hay đến đó với tư cách khách, thì dùng đờ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Quy trình", "title": "Ba bước chọn mạo từ",
     "data": {"cols": ["Bước", "Ví dụ", "Hỏi gì"], "rows": STEPS,
              "rule": "Đi đủ ba bước theo thứ tự: nhóm không mạo từ, đã xác định, rồi nói chung hay một cái."}, "lines": [
        {"say": "Gộp ba ngày lại thành một quy trình. Bước một: danh từ có thuộc nhóm không mạo từ không? Khái niệm chung, chất liệu, nơi chốn theo mục đích. Nếu có, lại đang dùng theo nghĩa chung, thì không dùng mạo từ. Nếu đã được xác định thì sang bước hai.", "show": "s1"},
        {"en": "Traffic is a big problem in big cities.", "vi": "Giao thông là một vấn đề lớn ở các thành phố lớn.", "gap": True},
        {"say": "Bước hai: nếu không, danh từ đã được xác định chưa? Nhắc lần hai, qua ngữ cảnh, thứ duy nhất, nhóm cố định. Có thì dùng đờ, số ít hay số nhiều đều vậy.", "show": "s2"},
        {"en": "The traffic on our street is getting worse.", "vi": "Giao thông trên phố chúng tôi ngày càng tệ.", "gap": True},
        {"say": "Bước ba: chưa xác định. Nói chung về một loại vật đếm được thì dùng số nhiều.", "show": "s3"},
        {"en": "Cars cause pollution.", "vi": "Ô tô gây ô nhiễm.", "gap": True},
        {"say": "Còn nói về một cái, nhắc lần đầu, thì dùng ây hoặc en theo âm đọc.", "show": "s4"},
        {"en": "I bought a car last year.", "vi": "Năm ngoái tôi mua một chiếc ô tô.", "gap": True},
        {"say": "Đi đủ ba bước theo thứ tự. Đừng nhảy thẳng tới quy tắc lần đầu ây, lần hai đờ. Viết xong một đoạn, soát từng danh từ theo ba bước này.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "cycle", "lines": [{"say": "Trước câu Speaking, học năm động từ cho bài viết về giao thông. Từ thứ nhất: đạp xe."}]},
    {"kind": "word", "headword": "emit", "lines": [{"say": "Từ thứ hai: thải ra. Danh từ của nó, khí thải, thường dùng ở số nhiều."}]},
    {"kind": "word", "headword": "pollute", "lines": [{"say": "Từ thứ ba: làm ô nhiễm. Câu ví dụ có đờ, vì không khí là thứ đã xác định quanh ta."}]},
    {"kind": "word", "headword": "invest", "lines": [{"say": "Từ thứ tư: đầu tư. Thường đi với giới từ in."}]},
    {"kind": "word", "headword": "reduce", "lines": [{"say": "Từ cuối: giảm. Câu ví dụ có hai danh từ không đếm được, không có mạo từ."}]},
    {"kind": "scene", "visual": "speaking_answer", "eyebrow": "IELTS Speaking Part 3", "title": "Bàn về khái niệm chung",
     "data": {"question": "Should cities spend more money on public transport?", "question_vi": "Thành phố có nên chi nhiều tiền hơn cho giao thông công cộng không?",
              "short": "Yes.", "parts": ANSWER,
              "rule": "Khái niệm chung, chất liệu: không mạo từ. Nói chung về một loại vật: số nhiều. Thứ đã xác định: the."}, "lines": [
        {"say": "Giám khảo hỏi thành phố có nên chi nhiều tiền hơn cho giao thông công cộng không."},
        {"en": "Should cities spend more money on public transport?", "show": "q"},
        {"say": "Chỉ đáp một chữ thì quá ngắn.", "show": "short"},
        {"say": "Câu một: trả lời thẳng. Giao thông công cộng là khái niệm chung, không có mạo từ."},
        {"en": "Yes, I think cities should invest more in public transport.", "vi": "Có, tôi nghĩ thành phố nên đầu tư nhiều hơn vào giao thông công cộng.", "gap": True, "show": "q1"},
        {"say": "Câu hai: giao thông nói chung không có mạo từ; ô tô nói chung ở số nhiều."},
        {"en": "Traffic is a serious problem, and cars pollute the air.", "vi": "Giao thông là vấn đề nghiêm trọng, và ô tô làm ô nhiễm không khí.", "gap": True, "show": "q2"},
        {"say": "Câu ba: xe buýt nói chung ở số nhiều, đi làm bằng xe buýt thì không có mạo từ."},
        {"en": "Buses reduce congestion, and many people go to work by bus.", "vi": "Xe buýt giảm ùn tắc, và nhiều người đi làm bằng xe buýt.", "gap": True, "show": "q3"},
        {"say": "Câu bốn: xe buýt của thành phố tôi, đã xác định, nên dùng đờ."},
        {"en": "In my city, the buses are old and slow.", "vi": "Ở thành phố tôi, xe buýt cũ và chậm.", "gap": True, "show": "q4"},
        {"say": "Khái niệm chung: không mạo từ. Nói chung về một loại vật: số nhiều. Thứ đã xác định: đờ. Hãy trả lời câu hỏi này bằng ý kiến của chính bạn.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Đi học thì không có mạo từ; đến ngôi trường với tư cách khách thì dùng đờ. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ, làm bài, rồi buổi 3 để xếp câu, nghe chép và viết.", "lines": [
        {"say": "Hết phần giảng của ngày ba. Bạn học các thẻ và từ trong app, làm bài, rồi sang buổi ba để xếp câu, nghe chép và viết về giao thông công cộng.", "show": "title"},
    ]},
]

RUBRIC = [
    {"criterion_vi": "Đúng đề, nội dung là của chính bạn", "max": 1, "note_vi": "Fluency and coherence"},
    {"criterion_vi": "Khái niệm chung và danh từ không đếm được không có mạo từ; nói chung dùng số nhiều; đã xác định dùng the", "max": 2, "note_vi": "Grammatical range"},
    {"criterion_vi": "Không viết a traffic, luggages, the education (nói chung); go to work, by bus không có mạo từ", "max": 2, "note_vi": "Grammatical accuracy"},
]


def reshape(sessions: list[dict], exercise_ids: list[str], card_of: dict[str, int]) -> list[dict]:
    """Sitting 1 teaches cards 1-2 (ideas in general, materials) with five uncountable nouns; sitting 2 cards 3-4
    (places by their purpose, the three steps) with five verbs; the production work is a third sitting without a lecture."""
    pats = [g for s in sessions[:2] for g in s["grammar"]]
    allcheck = [i for s in sessions[:2] for i in s["check"]]
    s1, s2 = sessions[0], sessions[1]
    rest = sessions[2:]
    all_words = [w for s in sessions[:2] for w in s["vocab"]]
    assert sorted(all_words) == sorted(S1_WORDS + S2_WORDS), all_words
    s1["vocab"], s2["vocab"] = S1_WORDS, S2_WORDS
    s1["grammar"], s2["grammar"] = pats[:2], pats[2:]
    quiz = [i for i in allcheck if i[5] in "IQT"]
    s1["check"] = sorted([i for i in quiz if card_of[i] < 2], key=lambda i: card_of[i])
    s2_all = sorted([i for i in quiz if card_of[i] >= 2], key=lambda i: card_of[i])
    s2["check"], spill = s2_all[:8], s2_all[8:]
    moved = spill + [i for i in allcheck if i not in quiz]
    s1["lecture"], s2["lecture"] = SITTING_1, SITTING_2
    s1["title_vi"] = "Buổi 1 · khái niệm chung, chất liệu: không mạo từ"
    s2["title_vi"] = "Buổi 2 · nơi chốn theo mục đích, ba bước chọn mạo từ"
    s1["can_do_vi"] = "Sau buổi này bạn không dùng mạo từ với khái niệm nói chung và chất liệu, đếm được hành lý, gạo, cát bằng đơn vị, và dùng the khi danh từ trừu tượng đã xác định."
    s2["can_do_vi"] = "Sau buổi này bạn phân biệt go to school với go to the school, nói đúng go to work, by bus, on foot, và chọn mạo từ cho một danh từ theo ba bước."
    s3 = {
        "title_vi": "Buổi 3 · vận dụng: xếp câu, gõ, nghe chép, viết",
        "can_do_vi": "Sau buổi này bạn tự xếp và gõ đúng câu không mạo từ, nghe chép được câu về giao thông, rồi viết vài câu về giao thông công cộng.",
        "use_vi": s1["use_vi"],
        "vocab": [],
        "check": moved,
    }
    assert set(s1["check"] + s2["check"] + moved) <= set(exercise_ids)
    return [s1, s2, s3] + rest
