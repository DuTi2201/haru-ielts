"""Week 4 · Day 2 (build day 42): the. Two lectures written by hand (lesson_audio.build_authored_lecture) and the day's
sittings reshaped around them. Same format as lecture_w4d1.py.

Sources: session 7 of the course, stages 3-4 (docs/WEEK4_PLAN.md, Day 2): the is used with singular AND plural nouns (the
mistake the teacher warns about most); second mention ("My dad bought me a car. But the car was blue."); specified by the
context of the sentence (my house → the dog guarding it; Vietnam → the drinks; Hanoi → the heat), by the speaker and the
culture ("I do not trust anyone, especially the government", said in a group from several countries), by the sentence before
in academic writing (tax return → the money → the amount: cohesion made by nouns, not verbs); nouns with a single existence
for people (the earth, the sun, the moon, the sea) against the other planets (Mars, Jupiter); the fixed groups (play the
piano; the police, the fire brigade; decades, the 1990s; the + adjective for a group of people; seas, rivers and regions
against continents); the Listening warning (a two-word answer that is the + noun).
Corrections made before use (docs/WEEK4_PLAN.md, last section): the 1990s are 1990-1999; "the medic" is not an organisation
(the police, the fire brigade are used); "The dog guarding is always on alert" becomes "The dog guarding it…"; East Europe
is not used.
The day's book items (A 1, 3, 10; B 2, 5, 8, 10) are not read out: the lectures use other seas, decades and planets.

Narration: the article the is called "mạo từ đờ" when the Vietnamese voice reads it on its own (it read "thể" for the).

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-05 (transport as a verb: /trænˈspɔːt/).
"""

PRON = {
    "park": "/pɑːk/",
    "brake": "/breɪk/",
    "queue": "/kjuː/",
    "transport": "/trænˈspɔːt/",
    "navigate": "/ˈnævɪɡeɪt/",
    "ferry": "/ˈferi/",
    "platform": "/ˈplætfɔːm/",
    "motorway": "/ˈməʊtəweɪ/",
    "port": "/pɔːt/",
    "coast": "/kəʊst/",
}

NOTES = {
    "park": "park a car: đỗ xe. Danh từ: a car park (bãi đỗ xe, kiểu Anh).",
    "brake": "Động từ và danh từ cùng dạng: brake hard, the brakes. Đừng nhầm với break (làm vỡ), cùng cách đọc.",
    "queue": "queue for something: xếp hàng chờ. Kiểu Anh dùng queue; kiểu Mỹ nói stand in line.",
    "transport": "Động từ nhấn âm thứ hai: trans-PORT. Danh từ nhấn âm đầu và không đếm được: public transport.",
    "navigate": "Tìm đường hoặc điều khiển hướng đi. Danh từ: navigation.",
    "ferry": "take the ferry / go by ferry: đi phà.",
    "platform": "the train leaves from platform 4: số sân ga đứng sau, không có the.",
    "motorway": "Đường cao tốc ở Anh. Kiểu Mỹ: highway hoặc freeway.",
    "port": "Cảng lớn cho tàu biển: a port city (thành phố cảng). Đến cảng: arrive at the port.",
    "coast": "on the coast: ở vùng ven biển; along the coast: dọc bờ biển.",
}

S1_WORDS = ["park", "brake", "queue", "transport", "navigate"]
S2_WORDS = ["ferry", "platform", "motorway", "port", "coast"]

SECOND = [
    {"key": "a1", "icon": "car", "head": "Số ít", "en": "My dad bought me a car. The car was blue.", "vi": "Lần hai: the car."},
    {"key": "a2", "icon": "checklist", "head": "Số nhiều", "en": "We bought some tickets, but the tickets were wrong.", "vi": "Lần hai: the tickets."},
    {"key": "a3", "icon": "magnifier", "head": "Xác định ngay trong câu", "en": "The hotel we stayed in was lovely.", "vi": "Cụm phía sau cho biết là cái nào."},
]

CONTEXT = [
    {"key": "c1", "head": "my house", "en": "I keep my house safe. The dog guarding it is always on alert.", "vi": "Con chó canh nhà mình."},
    {"key": "c2", "head": "Vietnam", "en": "Vietnam is cheap for tourists; the drinks are around one dollar.", "vi": "Đồ uống ở Việt Nam."},
    {"key": "c3", "head": "Hanoi", "en": "Many people in Hanoi hate the heat in summer.", "vi": "Cái nóng của Hà Nội."},
]

SPEAKER = [
    {"key": "s1", "who": "A", "tag": "Một người Ấn Độ", "en": "I don't trust anyone, especially the government.", "vi": "Tôi không tin ai cả, nhất là chính phủ."},
    {"key": "s2", "who": "B", "tag": "Một người Anh gật đầu", "en": "The government never listens to us.", "vi": "Chính phủ chẳng bao giờ nghe dân."},
]

CHAIN = [
    {"key": "n1", "head": "Câu 1", "en": "Many people get a tax refund every year.", "vi": "Danh từ mới: a tax refund."},
    {"key": "n2", "head": "Câu 2", "en": "Some save the money.", "vi": "the money: chính khoản hoàn thuế đó."},
    {"key": "n3", "head": "Câu 3", "en": "Others think the amount is too small to matter.", "vi": "the amount: số tiền của khoản đó."},
]

UNIQUE = [
    {"key": "u1", "icon": "star", "head": "Có the", "en": "The moon is bright tonight.", "vi": "Thứ duy nhất trong đời sống con người."},
    {"key": "u2", "icon": "rocket", "head": "Không the", "en": "Mars is called the Red Planet.", "vi": "Tên riêng của một hành tinh."},
]

GROUPS = [
    {"key": "g1", "head": "Nhạc cụ", "en": "She plays the piano.", "vi": "play the + nhạc cụ"},
    {"key": "g2", "head": "Tổ chức công", "en": "Someone called the police.", "vi": "the police, the fire brigade"},
    {"key": "g3", "head": "Thập kỷ", "en": "Cars became cheaper in the 1990s.", "vi": "Từ 1990 đến 1999"},
    {"key": "g4", "head": "Nhóm người", "en": "The government should help the old.", "vi": "the + tính từ, không thêm s"},
    {"key": "g5", "head": "Đại dương, biển, sông", "en": "We sailed across the Pacific.", "vi": "Châu lục thì không: Asia"},
]

ANSWER = [
    {"key": "q1", "role": "Nhắc lần đầu", "tense": "a", "en": "Last summer we took a ferry to an island near Ha Long.", "vi": "Hè năm ngoái chúng tôi đi phà ra một hòn đảo gần Hạ Long."},
    {"key": "q2", "role": "Nhắc lại", "tense": "the", "en": "The ferry was slow, but the views were beautiful.", "vi": "Phà chạy chậm nhưng cảnh rất đẹp."},
    {"key": "q3", "role": "Xác định bằng cụm phía sau", "tense": "the", "en": "The hotel we stayed in was right on the coast.", "vi": "Khách sạn chúng tôi ở nằm ngay bờ biển."},
    {"key": "q4", "role": "Thứ duy nhất", "tense": "the", "en": "We watched the sun go down over the sea.", "vi": "Chúng tôi ngắm mặt trời lặn trên biển."},
]

SITTING_1 = [
    {"kind": "title", "hook": "Nhiều chiếc vé thì có dùng the được không?", "lines": [
        {"say": "Bạn mua mấy chiếc vé tàu, rồi phát hiện vé bị sai. Câu sau, bạn có viết đờ trước chữ vé ở số nhiều được không?", "show": "hook"},
        {"say": "Buổi này học đờ cho cả số ít và số nhiều, rồi những cách một danh từ được xác định mà không cần nhắc lại."},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Bản chất", "title": "the dùng cho cả số ít và số nhiều",
     "data": {"rows": SECOND, "rule": "Đã xác định thì dùng the, số ít, số nhiều hay không đếm được đều vậy."}, "lines": [
        {"say": "Lỗi hay gặp nhất với đờ: nghĩ đờ chỉ đi với số ít. Bắt đầu với một chiếc xe. Câu đầu giới thiệu, câu sau nhắc lại.", "show": "a1"},
        {"en": "My dad bought me a car. The car was blue.", "vi": "Bố mua cho tôi một chiếc ô tô. Chiếc xe màu xanh.", "gap": True},
        {"say": "Giờ là nhiều chiếc vé. Câu sau vẫn dùng đờ, vì người nghe đã biết là những chiếc vé nào.", "show": "a2"},
        {"en": "We bought some tickets, but the tickets were wrong.", "vi": "Chúng tôi mua mấy chiếc vé, nhưng vé bị sai.", "gap": True},
        {"say": "Không cần nhắc lần hai. Cụm đứng ngay sau danh từ cũng cho biết là cái nào: khách sạn mà chúng tôi đã ở.", "show": "a3"},
        {"en": "The hotel we stayed in was lovely.", "vi": "Khách sạn chúng tôi ở rất đẹp.", "gap": True},
        {"say": "Đã xác định thì dùng đờ. Số ít, số nhiều hay danh từ không đếm được đều vậy.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Ranh giới", "title": "Xác định qua ngữ cảnh trong câu",
     "data": {"cols": ["Nhờ", "Câu", "Nghĩa là"], "rows": CONTEXT,
              "rule": "Một danh từ khác trong câu đã cho biết là cái nào: dùng the, kể cả khi mới nhắc lần đầu."}, "lines": [
        {"say": "Có khi danh từ mới xuất hiện lần đầu mà vẫn dùng đờ. Con chó nào? Con chó canh chính ngôi nhà của tôi, không phải con chó nhà hàng xóm.", "show": "c1"},
        {"en": "I keep my house safe. The dog guarding it is always on alert.", "vi": "Tôi giữ nhà an toàn. Con chó canh nhà lúc nào cũng cảnh giác.", "gap": True},
        {"say": "Đồ uống nào? Đồ uống ở Việt Nam. Danh từ số nhiều, vẫn có đờ.", "show": "c2"},
        {"en": "Vietnam is cheap for tourists; the drinks are around one dollar.", "vi": "Việt Nam rẻ với khách du lịch; đồ uống khoảng một đô la.", "gap": True},
        {"say": "Cái nóng nào? Cái nóng mùa hè của Hà Nội.", "show": "c3"},
        {"en": "Many people in Hanoi hate the heat in summer.", "vi": "Nhiều người ở Hà Nội ghét cái nóng mùa hè.", "gap": True},
        {"say": "Một danh từ khác trong câu đã cho biết là cái nào, thì dùng đờ, kể cả khi mới nhắc lần đầu. Tiếng Việt cũng xác định như vậy, nhưng không có mạo từ tương đương đờ, nên người Việt rất hay quên đờ khi viết.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "chat_dialogue", "eyebrow": "Người nói", "title": "Chính phủ nào?",
     "data": {"names": {"A": "Anh Raj", "B": "Anh Tom"}, "turns": SPEAKER,
              "rule": "Người nói và người nghe cùng hiểu là cái nào: dùng the. Ai cũng hiểu chính phủ là chính phủ nước mình."}, "lines": [
        {"say": "Một nhóm bạn đến từ nhiều nước ngồi nói chuyện. Một người Ấn Độ nói.", "show": "s1"},
        {"en": "I don't trust anyone, especially the government.", "vi": "Tôi không tin ai cả, nhất là chính phủ.", "gap": True},
        {"say": "Một người Anh gật đầu và đáp lại.", "show": "s2"},
        {"en": "The government never listens to us.", "vi": "Chính phủ chẳng bao giờ nghe dân.", "gap": True, "recap": False},
        {"say": "Hai người nói về hai chính phủ khác nhau, mà ai cũng dùng đờ. Vì sao? Mỗi người hiểu ngầm đó là chính phủ nước mình. Người nói đã xác định giúp người nghe.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "IELTS Writing", "title": "Nối câu bằng danh từ",
     "data": {"cols": ["Câu", "Ví dụ", "Vì sao"], "rows": CHAIN,
              "rule": "Câu trước giới thiệu, câu sau nhắc lại bằng the: các câu nối với nhau qua danh từ."}, "lines": [
        {"say": "Trong một đoạn văn học thuật, câu đầu giới thiệu một khoản tiền hoàn thuế.", "show": "n1"},
        {"en": "Many people get a tax refund every year.", "vi": "Nhiều người được hoàn thuế mỗi năm.", "gap": True},
        {"say": "Câu sau nói về số tiền nào? Chính khoản hoàn thuế vừa nói, nên dùng đờ.", "show": "n2"},
        {"en": "Some save the money.", "vi": "Có người để dành số tiền đó.", "gap": True},
        {"say": "Câu sau nữa vẫn nói về khoản đó: con số của nó.", "show": "n3"},
        {"en": "Others think the amount is too small to matter.", "vi": "Có người cho rằng khoản ấy quá nhỏ để đáng bận tâm.", "gap": True},
        {"say": "Các câu nối với nhau qua danh từ, không qua động từ. Đó là một phần của tiêu chí liên kết trong IELTS Writing. Bỏ đờ ở đây là đứt mạch của đoạn văn.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "park", "lines": [{"say": "Năm động từ của buổi này đều về xe cộ. Từ thứ nhất: đỗ xe."}]},
    {"kind": "word", "headword": "brake", "lines": [{"say": "Từ thứ hai: phanh. Cách đọc giống hệt từ làm vỡ, nhưng viết khác."}]},
    {"kind": "word", "headword": "queue", "lines": [{"say": "Từ thứ ba: xếp hàng. Năm chữ cái, mà chỉ đọc một âm tiết."}]},
    {"kind": "word", "headword": "transport", "lines": [{"say": "Từ thứ tư: vận chuyển. Khi là động từ, trọng âm rơi vào âm tiết thứ hai."}]},
    {"kind": "word", "headword": "navigate", "lines": [{"say": "Từ cuối: tìm đường. Câu ví dụ có đờ, vì đó là thành phố bạn đang ở."}]},
    {"kind": "recap", "lines": [
        {"say": "Vé bị sai: the tickets, có đờ dù là số nhiều. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ của buổi này, rồi làm bài.", "lines": [
        {"say": "Hết buổi một. Bạn học các thẻ và từ trong app, rồi làm bài. Buổi hai học thứ duy nhất và các nhóm có đờ.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "the moon thì có the, sao Mars thì không: vì sao?", "lines": [
        {"say": "Người ta nói the moon, the sun, nhưng lại nói Mars, Jupiter, không có đờ. Vì sao lại khác nhau như vậy?", "show": "hook"},
        {"say": "Buổi này học thứ duy nhất, các nhóm luôn có đờ, rồi một mẹo cho bài nghe."},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Thứ duy nhất", "title": "Duy nhất với con người",
     "data": {"rows": UNIQUE, "rule": "the sun, the moon, the earth, the sea: duy nhất trong đời sống con người. Các hành tinh khác chỉ có tên riêng."}, "lines": [
        {"say": "Mặt trăng, mặt trời, trái đất, biển: với con người, mỗi thứ chỉ có một, nên luôn có đờ.", "show": "u1"},
        {"en": "The moon is bright tonight.", "vi": "Tối nay trăng sáng.", "gap": True},
        {"en": "The sun rises in the east.", "vi": "Mặt trời mọc ở đằng đông.", "gap": True},
        {"say": "Còn sao Hỏa, sao Mộc thì không có đờ. Nhìn từ xa, trái đất cũng chỉ là một chấm sáng giữa hàng tỷ thiên thể. Chỉ những thứ gắn với đời sống con người mới thành duy nhất; các hành tinh khác chỉ có tên riêng.", "show": "u2"},
        {"en": "Mars is called the Red Planet.", "vi": "Sao Hỏa được gọi là hành tinh đỏ.", "gap": True},
        {"say": "Mặt trời, mặt trăng, trái đất, biển: có đờ. Tên các hành tinh khác: không có đờ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Nhóm cố định", "title": "Năm nhóm có the",
     "data": {"cols": ["Nhóm", "Ví dụ", "Ghi nhớ"], "rows": GROUPS,
              "rule": "Nhạc cụ, tổ chức công, thập kỷ, nhóm người, đại dương, biển, sông, dãy núi: có the. Châu lục, thành phố, núi đơn lẻ: không có the."}, "lines": [
        {"say": "Một số nhóm thường đi với đờ, không cần xét ngữ cảnh. Nhóm một: chơi nhạc cụ.", "show": "g1"},
        {"en": "She plays the piano.", "vi": "Cô ấy chơi đàn piano.", "gap": True},
        {"say": "Nhóm hai: các tổ chức công, như cảnh sát hay đội cứu hỏa.", "show": "g2"},
        {"en": "Someone called the police.", "vi": "Có người đã gọi cảnh sát.", "gap": True},
        {"say": "Nhóm ba: thập kỷ. Những năm chín mươi là từ năm một nghìn chín trăm chín mươi đến hết năm chín mươi chín. Luôn có đờ đứng trước, đuôi ét đứng sau.", "show": "g3"},
        {"en": "Cars became cheaper in the 1990s.", "vi": "Ô tô rẻ hơn vào những năm 1990.", "gap": True},
        {"say": "Nhóm bốn: đờ cộng một tính từ để chỉ một nhóm người, như người giàu, người già. Cụm này mang nghĩa số nhiều nhưng không thêm đuôi ét.", "show": "g4"},
        {"en": "The government should help the old.", "vi": "Chính phủ nên giúp người già.", "gap": True},
        {"say": "Nhóm năm: đại dương, biển, sông, dãy núi, cùng một số vùng như đồng bằng sông Cửu Long. Châu lục thì ngược lại: không có đờ.", "show": "g5"},
        {"en": "We sailed across the Pacific.", "vi": "Chúng tôi đi thuyền băng qua Thái Bình Dương.", "gap": True},
        {"en": "Japan is in Asia.", "vi": "Nhật Bản ở châu Á.", "gap": True, "recap": False},
        {"say": "Năm nhóm này có đờ. Châu lục, thành phố và một ngọn núi đơn lẻ thì không có đờ.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "ferry", "lines": [{"say": "Trước câu Speaking, học năm danh từ về bến bãi và đường sá. Từ thứ nhất: phà."}]},
    {"kind": "word", "headword": "platform", "lines": [{"say": "Từ thứ hai: sân ga. Số của sân ga đứng phía sau và không có đờ."}]},
    {"kind": "word", "headword": "motorway", "lines": [{"say": "Từ thứ ba: đường cao tốc, cách gọi của người Anh."}]},
    {"kind": "word", "headword": "port", "lines": [{"say": "Từ thứ tư: cảng biển. Đề nghe cho hai từ thì đờ cộng một danh từ vẫn nằm trong giới hạn."}]},
    {"kind": "word", "headword": "coast", "lines": [{"say": "Từ cuối: bờ biển. Câu ví dụ có đờ, vì đó là bờ biển của vùng đang nói tới."}]},
    {"kind": "scene", "visual": "speaking_answer", "eyebrow": "IELTS Speaking Part 2", "title": "Kể một chuyến đi bằng the",
     "data": {"question": "Describe a trip you took to the sea.", "question_vi": "Kể về một chuyến đi biển của bạn.",
              "short": "I went to the sea.", "parts": ANSWER,
              "rule": "Nhắc lần đầu: a. Nhắc lại, hay xác định bằng cụm phía sau: the. Thứ duy nhất như mặt trời, biển: the."}, "lines": [
        {"say": "Đề nói kể về một chuyến đi biển."},
        {"en": "Describe a trip you took to the sea.", "show": "q"},
        {"say": "Một câu thì quá ngắn.", "show": "short"},
        {"say": "Câu một: giới thiệu chiếc phà lần đầu."},
        {"en": "Last summer we took a ferry to an island near Ha Long.", "vi": "Hè năm ngoái chúng tôi đi phà ra một hòn đảo gần Hạ Long.", "gap": True, "show": "q1"},
        {"say": "Câu hai: nhắc lại chiếc phà bằng đờ. Cảnh nào? Cảnh trên chuyến phà đó, nên cũng có đờ."},
        {"en": "The ferry was slow, but the views were beautiful.", "vi": "Phà chạy chậm nhưng cảnh rất đẹp.", "gap": True, "show": "q2"},
        {"say": "Câu ba: khách sạn được xác định bằng cụm phía sau."},
        {"en": "The hotel we stayed in was right on the coast.", "vi": "Khách sạn chúng tôi ở nằm ngay bờ biển.", "gap": True, "show": "q3"},
        {"say": "Câu bốn: mặt trời và biển, hai thứ duy nhất."},
        {"en": "We watched the sun go down over the sea.", "vi": "Chúng tôi ngắm mặt trời lặn trên biển.", "gap": True, "show": "q4"},
        {"say": "Nhắc lần đầu: ây. Nhắc lại, hay xác định bằng cụm phía sau: đờ. Thứ duy nhất như mặt trời, biển: đờ. Hãy kể lại chuyến đi của chính bạn theo bốn bước này.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Mặt trăng có đờ vì duy nhất với con người; sao Hỏa thì không. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ, làm bài, rồi buổi 3 để xếp câu, nghe chép và viết.", "lines": [
        {"say": "Hết phần giảng của ngày hai. Bạn học các thẻ và từ trong app, làm bài, rồi sang buổi ba để xếp câu, nghe chép và kể một chuyến đi của bạn.", "show": "title"},
    ]},
]

RUBRIC = [
    {"criterion_vi": "Đúng đề, nội dung là của chính bạn", "max": 1, "note_vi": "Fluency and coherence"},
    {"criterion_vi": "Nhắc lần đầu: a / an; nhắc lại hoặc xác định bằng cụm phía sau: the; thứ duy nhất: the", "max": 2, "note_vi": "Grammatical range"},
    {"criterion_vi": "the đúng với số ít và số nhiều; tên riêng đúng (the sea, the coast; Asia, Mars không có the)", "max": 2, "note_vi": "Grammatical accuracy"},
]


def reshape(sessions: list[dict], exercise_ids: list[str], card_of: dict[str, int]) -> list[dict]:
    """Sitting 1 teaches cards 1-2 (singular and plural, second mention; specified by the context, the speaker and the
    sentence before) with five verbs; sitting 2 cards 3-4 (one of a kind, the fixed groups) with five nouns; the
    production work is a third sitting without a lecture."""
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
    s1["title_vi"] = "Buổi 1 · the với số ít và số nhiều, xác định qua ngữ cảnh"
    s2["title_vi"] = "Buổi 2 · thứ duy nhất và các nhóm có the"
    s1["can_do_vi"] = "Sau buổi này bạn dùng the cho cả số ít và số nhiều khi danh từ đã được nhắc, hoặc được xác định qua ngữ cảnh, người nói hay câu trước."
    s2["can_do_vi"] = "Sau buổi này bạn dùng đúng the với thứ duy nhất và các nhóm cố định, và biết khi nào tên riêng không có the."
    s3 = {
        "title_vi": "Buổi 3 · vận dụng: xếp câu, gõ, nghe chép, viết",
        "can_do_vi": "Sau buổi này bạn tự xếp và gõ đúng câu có the, nghe chép được câu có the, rồi kể một chuyến đi bằng a và the.",
        "use_vi": s1["use_vi"],
        "vocab": [],
        "check": moved,
    }
    assert set(s1["check"] + s2["check"] + moved) <= set(exercise_ids)
    return [s1, s2, s3] + rest
