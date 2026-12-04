"""Week 4 · Day 1 (build day 41): a and an. Two lectures written by hand (lesson_audio.build_authored_lecture) and the
day's sittings reshaped around them. Same format as lecture_w3d1.py.

Sources: session 7 of the course, stages 1-2 (docs/WEEK4_PLAN.md, Day 1): articles leave almost no room for choice (the
context decides); the four conditions of a (countable, singular, first mentioned, not specified); "not specified" against
"specified by the context" (standing in a street: "The restaurant close by is pretty good"); the golden rule that a
countable noun in general is plural ("I like cars", never "I like car"; "I have a car. The car is red." against "I like
cars. Cars are useful."); an is a with one more condition, a vowel sound, and the words that start with u, eu, o but are
read /j/ or /w/ (university, uniform, European, unique, one); stage 6, exercise A items 4, 6, 7 and B items 1, 4, 6, 7
(a headache, work as a waiter, take a taxi; a new teacher, a unique opportunity, an honour, a good chance).
Corrections made before use (docs/WEEK4_PLAN.md, last section): "I like a car" is not taught as wrong in every context,
only as not the way to say one likes cars in general.

Narration: the single letters a and an cannot be read by the voices on their own; the narration calls them "mạo từ ây"
and "mạo từ en" and the English examples carry them inside English sentences.

Narration: the article the is called "mạo từ đờ" when the Vietnamese voice reads it on its own (it read "thể" for the).

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-05. A word without a checked entry has none.
"""

PRON = {
    "board": "/bɔːd/",
    "delay": "/dɪˈleɪ/",
    "cancel": "/ˈkænsl/",
    "rent": "/rent/",
    "overtake": "/ˌəʊvəˈteɪk/",
    "vehicle": "/ˈviːəkl/",
    "passenger": "/ˈpæsɪndʒə(r)/",
    "journey": "/ˈdʒɜːni/",
    "fare": "/feə(r)/",
    "airport": "/ˈeəpɔːt/",
}

# a line under each word: how it is used, or what it is easily mixed up with
NOTES = {
    "board": "board a plane / a train / a bus: lên máy bay, tàu, xe. Cụm: on board (ở trên tàu, xe).",
    "delay": "Hay dùng ở bị động: The flight was delayed. Danh từ cùng dạng: a delay.",
    "cancel": "cancel a flight / a meeting. Bị động: The train was cancelled. Kiểu Anh viết hai chữ l.",
    "rent": "rent a car / a flat: trả tiền để dùng trong một thời gian. Danh từ rent: tiền thuê nhà.",
    "overtake": "Vượt một xe đang đi cùng chiều. Quá khứ: overtook, phân từ: overtaken.",
    "vehicle": "Từ chung cho ô tô, xe buýt, xe tải. Chữ h không đọc: /ˈviːəkl/.",
    "passenger": "Người đi trên tàu, xe, máy bay mà không lái. Người lái: driver.",
    "journey": "Chuyến đi từ nơi này đến nơi khác, nhất là đi xa hoặc đi đều đặn: the journey to work.",
    "fare": "Tiền vé tàu, xe, máy bay: bus fares, a taxi fare. Đừng nhầm với fair (công bằng), cùng cách đọc.",
    "airport": "an airport: âm đầu là nguyên âm /eə/ nên dùng an.",
}

S1_WORDS = ["board", "delay", "cancel", "rent", "overtake"]
S2_WORDS = ["vehicle", "passenger", "journey", "fare", "airport"]

FOUR = [
    {"key": "c1", "head": "Đếm được", "en": "a ticket, a bus", "vi": "Không dùng với danh từ không đếm được."},
    {"key": "c2", "head": "Số ít", "en": "a car", "vi": "Không dùng với số nhiều."},
    {"key": "c3", "head": "Nhắc lần đầu", "en": "I have a car. The car is red.", "vi": "Lần sau đã biết là xe nào: the."},
    {"key": "c4", "head": "Chưa xác định", "en": "There's a bus stop near here.", "vi": "Chưa biết là trạm nào."},
]

CAFE = [
    {"key": "k1", "who": "A", "tag": "Chưa biết quán nào", "en": "There's a good café in this town.", "vi": "Thị trấn này có một quán cà phê ngon."},
    {"key": "k2", "who": "A", "tag": "Đứng ngay góc phố", "en": "The café on the corner is pretty good.", "vi": "Quán ở góc phố này khá ngon."},
]

GENERAL = [
    {"key": "g1", "icon": "car", "head": "Một chiếc, của tôi", "en": "I have a car. The car is red.", "vi": "Lần hai đã biết là xe nào: the."},
    {"key": "g2", "icon": "star", "head": "Nói chung", "en": "I like cars. Cars are very useful.", "vi": "Lần hai vẫn là cars."},
]

THREE = [
    {"key": "t1", "wrong": "I like car.", "right": "I like cars.", "why": "Danh từ đếm được không đứng trơ một mình."},
    {"key": "t2", "wrong": "I like a car.", "right": "I like cars.", "why": "Muốn nói thích ô tô nói chung thì dùng số nhiều."},
    {"key": "t3", "wrong": "I'd like to have car.", "right": "I'd like to have a car.", "why": "Muốn có một chiếc: thêm mạo từ ây."},
]

SOUND = [
    {"key": "s1", "head": "an + nguyên âm", "en": "an airport, an orange car", "vi": "Âm đầu là nguyên âm."},
    {"key": "s2", "head": "a + /j/", "en": "a university, a uniform, a European city", "vi": "Viết chữ u, eu nhưng đọc /j/."},
    {"key": "s3", "head": "a + /w/", "en": "a one-way ticket", "vi": "Viết chữ o nhưng đọc /w/."},
    {"key": "s4", "head": "an + h không đọc", "en": "an hour, an honour", "vi": "Âm đầu là nguyên âm."},
]

PHRASES = [
    {"key": "p1", "icon": "user_icon", "head": "Nói về nghề", "en": "My brother works as a chef.", "vi": "Một người trong nghề."},
    {"key": "p2", "icon": "drop", "head": "Đau đầu", "en": "I went home early because I had a headache.", "vi": "headache luôn đếm được."},
    {"key": "p3", "icon": "car", "head": "Bắt một chiếc", "en": "The trains have stopped, so we'll have to take a taxi.", "vi": "Chiếc nào cũng được."},
    {"key": "p4", "icon": "star", "head": "Một khả năng, một vinh dự", "en": "There's a good chance the flight will be delayed.", "vi": "It's an honour to… cũng vậy."},
]

ANSWER = [
    {"key": "q1", "role": "Trả lời thẳng", "tense": "a / an", "en": "I usually take a bus to work.", "vi": "Tôi thường đi làm bằng xe buýt."},
    {"key": "q2", "role": "Nói chung", "tense": "số nhiều", "en": "Buses are cheap, but they are often late.", "vi": "Xe buýt rẻ nhưng hay trễ."},
    {"key": "q3", "role": "Một chiếc, nhắc lại", "tense": "a rồi the", "en": "I have a bike too, but the bike is quite old.", "vi": "Tôi cũng có xe đạp, nhưng chiếc xe khá cũ."},
    {"key": "q4", "role": "Một chuyến cụ thể", "tense": "a", "en": "Last week I had to take a taxi because I had a headache.", "vi": "Tuần trước tôi phải đi taxi vì bị đau đầu."},
]

SITTING_1 = [
    {"kind": "title", "hook": "I like car, I like a car hay I like cars: câu nào người bản xứ nói?", "lines": [
        {"say": "Bạn muốn nói: tôi thích ô tô. Có ba cách viết. Cách nào là câu người bản xứ thật sự nói?", "show": "hook"},
        {"en": "I like car. I like a car. I like cars."},
        {"say": "Buổi này học bốn điều kiện của mạo từ ây, rồi quy tắc quan trọng nhất của cả chủ đề: nói chung thì dùng số nhiều."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Bản chất", "title": "Mạo từ không có chỗ cho tùy chọn",
     "data": {"cols": ["Điều kiện", "Ví dụ", "Nghĩa là"], "rows": FOUR,
              "rule": "Đủ bốn điều kiện mới dùng mạo từ ây: đếm được, số ít, nhắc lần đầu, chưa xác định."}, "lines": [
        {"say": "Với các thì, bạn còn được chọn cách nói. Với mạo từ thì gần như không: ngữ cảnh quyết định phải dùng mạo từ nào, hay không dùng gì. Vậy khi nào dùng mạo từ ây? Có bốn điều kiện. Thứ nhất: danh từ đếm được.", "show": "c1"},
        {"say": "Thứ hai: số ít. Một chiếc xe, không phải nhiều chiếc.", "show": "c2"},
        {"say": "Thứ ba: nhắc tới lần đầu. Nghe hai câu này.", "show": "c3"},
        {"en": "I have a car. The car is red.", "vi": "Tôi có một chiếc ô tô. Chiếc xe màu đỏ.", "gap": True},
        {"say": "Câu đầu giới thiệu chiếc xe lần đầu. Sang câu sau, người nghe đã biết là xe nào, nên dùng đờ."},
        {"say": "Thứ tư: chưa xác định. Người nghe chưa biết đó là cái nào.", "show": "c4"},
        {"en": "There's a bus stop near here.", "vi": "Gần đây có một trạm xe buýt.", "gap": True},
        {"say": "Thiếu một điều kiện là không dùng mạo từ ây. Đủ cả bốn mới dùng.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "chat_dialogue", "eyebrow": "Ranh giới", "title": "Nhắc lần đầu mà đã xác định",
     "data": {"names": {"A": "Bạn"}, "turns": CAFE,
              "rule": "Ngữ cảnh đã cho biết là cái nào thì dùng the, kể cả khi mới nhắc lần đầu."}, "lines": [
        {"say": "Điều kiện thứ tư hay bị bỏ qua. Bạn kể với một người bạn ở xa: thị trấn này có một quán cà phê ngon. Người nghe chưa biết quán nào.", "show": "k1"},
        {"en": "There's a good café in this town.", "vi": "Thị trấn này có một quán cà phê ngon.", "gap": True},
        {"say": "Bây giờ hai người đang đứng ở góc phố, quán ở ngay đó. Bạn mới nhắc tới quán lần đầu, nhưng chỗ đứng đã cho biết là quán nào.", "show": "k2"},
        {"en": "The café on the corner is pretty good.", "vi": "Quán cà phê ở góc phố khá ngon.", "gap": True},
        {"say": "Vì vậy, học thuộc lần đầu dùng ây, lần hai dùng đờ là chưa đủ. Ngữ cảnh đã cho biết là cái nào thì dùng đờ, kể cả khi mới nhắc lần đầu.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Quy tắc vàng", "title": "Nói chung thì dùng số nhiều",
     "data": {"rows": GENERAL, "rule": "Nói chung về một loại vật đếm được: cách tự nhiên nhất là số nhiều, không mạo từ, dù nhắc lần thứ mấy."}, "lines": [
        {"say": "Quay lại câu hỏi đầu buổi. Thử đặt hai cặp câu cạnh nhau. Cặp thứ nhất nói về chiếc xe của tôi.", "show": "g1"},
        {"en": "I have a car. The car is red.", "vi": "Tôi có một chiếc ô tô. Chiếc xe màu đỏ.", "gap": True, "recap": False},
        {"say": "Cặp thứ hai nói về ô tô nói chung. Để ý câu thứ hai.", "show": "g2"},
        {"en": "I like cars. Cars are very useful.", "vi": "Tôi thích ô tô. Ô tô rất có ích.", "gap": True},
        {"say": "Câu sau vẫn là cars, không có đờ. Ở đây không có chủ thể nào định hình chiếc xe; nói lần thứ nhất hay lần thứ hai cũng vậy. Khi nói chung về một loại vật đếm được, cách tự nhiên nhất là số nhiều, không mạo từ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "fix_pairs", "eyebrow": "Ba cách nói", "title": "Câu nào nói đúng ý mình?",
     "data": {"rows": THREE, "rule": "Thích nói chung: số nhiều. Muốn có một chiếc: mạo từ ây."}, "lines": [
        {"say": "Cách thứ nhất sai ngữ pháp: danh từ đếm được số ít không được đứng trơ một mình.", "show": "t1"},
        {"say": "Cách thứ hai không sai ngữ pháp, nhưng không ai nói vậy khi muốn nói mình thích ô tô nói chung.", "show": "t2"},
        {"en": "I like cars.", "vi": "Tôi thích ô tô.", "gap": True, "recap": False},
        {"say": "Còn nếu muốn nói mình muốn có một chiếc xe, câu đổi khác: lúc này là một chiếc, nhắc lần đầu, nên có mạo từ ây.", "show": "t3"},
        {"en": "I'd like to have a car one day.", "vi": "Một ngày nào đó tôi muốn có một chiếc ô tô.", "gap": True},
        {"say": "Với bài viết Task 2 cũng vậy: nói về xe đạp nói chung thì viết số nhiều.", "recap": False},
        {"en": "Bicycles don't cause pollution.", "vi": "Xe đạp không gây ô nhiễm.", "gap": True},
        {"say": "Thích hay bàn về một loại vật nói chung: số nhiều. Muốn có, hay kể về một chiếc: mạo từ ây.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "board", "lines": [{"say": "Năm động từ của buổi này đều về đi lại. Từ thứ nhất: lên tàu, lên xe, lên máy bay."}]},
    {"kind": "word", "headword": "delay", "lines": [{"say": "Từ thứ hai: làm chậm, hoãn lại. Thường gặp ở thể bị động, khi chuyến bay bị hoãn."}]},
    {"kind": "word", "headword": "cancel", "lines": [{"say": "Từ thứ ba: hủy. Câu ví dụ có đờ, vì chuyến tàu cuối là một chuyến đã xác định."}]},
    {"kind": "word", "headword": "rent", "lines": [{"say": "Từ thứ tư: thuê nhà, thuê xe. Câu ví dụ có mạo từ ây: một chiếc xe, nhắc lần đầu."}]},
    {"kind": "word", "headword": "overtake", "lines": [{"say": "Từ cuối: vượt một xe đang đi cùng chiều."}]},
    {"kind": "recap", "lines": [
        {"say": "Thích ô tô nói chung thì nói cars, không phải car hay một chiếc car. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ của buổi này, rồi làm bài.", "lines": [
        {"say": "Hết buổi một. Bạn học các thẻ và từ trong app, rồi làm bài. Buổi hai học khi nào dùng mạo từ en thay cho mạo từ ây, cùng các cụm quen có hai mạo từ này.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "Một trường đại học: viết an university hay a university?", "lines": [
        {"say": "Bạn viết: em tôi học ở một trường đại học. Chữ university khi viết bắt đầu bằng một nguyên âm. Vậy dùng mạo từ en, đúng không?", "show": "hook"},
        {"say": "Buổi này học cách chọn giữa hai mạo từ ây và en, rồi những cụm quen luôn có hai mạo từ này."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Công thức", "title": "Nhìn âm đọc, không nhìn chữ cái",
     "data": {"cols": ["Quy tắc", "Ví dụ", "Vì sao"], "rows": SOUND,
              "rule": "Chọn ây hay en theo âm đọc đầu tiên. Âm đầu là nguyên âm thì dùng en; là /j/ hoặc /w/ thì dùng ây."}, "lines": [
        {"say": "Mạo từ en có đủ bốn điều kiện của mạo từ ây, thêm đúng một điều kiện: từ phía sau bắt đầu bằng một nguyên âm khi đọc.", "show": "s1"},
        {"en": "Our flight leaves from an airport outside the city.", "vi": "Chuyến bay của chúng tôi cất cánh từ một sân bay ngoài thành phố.", "gap": True},
        {"say": "Quay lại trường đại học. Tra phiên âm: âm đầu của university không phải nguyên âm, mà giống âm đầu của từ you. Vì vậy dùng mạo từ ây. Uniform và European cũng thế.", "show": "s2"},
        {"en": "She studies at a university in Seoul.", "vi": "Cô ấy học ở một trường đại học ở Seoul.", "gap": True},
        {"say": "Chữ unique cũng vậy: một trải nghiệm có một không hai.", "recap": False},
        {"en": "It was a unique experience.", "vi": "Đó là một trải nghiệm có một không hai.", "gap": True, "recap": False},
        {"say": "Chữ one-way có âm đầu giống từ we, nên cũng dùng mạo từ ây.", "show": "s3"},
        {"en": "I bought a one-way ticket.", "vi": "Tôi mua một vé một chiều.", "gap": True},
        {"say": "Ngược lại, hour và honour viết bằng chữ hát, nhưng chữ hát không đọc. Âm đầu là nguyên âm, nên dùng mạo từ en.", "show": "s4"},
        {"en": "The flight leaves in an hour.", "vi": "Một tiếng nữa chuyến bay cất cánh.", "gap": True},
        {"say": "Phần lớn từ bắt đầu bằng nguyên âm khi viết đi với en. Phần còn lại có âm đầu như you hoặc we, nên dùng ây. Phân vân thì tra phiên âm rồi nhìn âm đầu tiên.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Cụm quen", "title": "Bốn cụm luôn có ây hoặc en",
     "data": {"rows": PHRASES, "rule": "Nghề, cơn đau đầu, bắt một chiếc taxi, một khả năng: học theo cụm, có mạo từ ây hoặc en."}, "lines": [
        {"say": "Một số cụm luôn có ây hoặc en. Thứ nhất: nói về nghề, sau cụm work as.", "show": "p1"},
        {"en": "My brother works as a chef.", "vi": "Anh tôi làm đầu bếp.", "gap": True},
        {"say": "Thứ hai: cơn đau đầu. Headache luôn đếm được, nên có mạo từ ây. Đừng dùng động từ be với nó; dùng have.", "show": "p2"},
        {"en": "I went home early because I had a headache.", "vi": "Tôi về sớm vì bị đau đầu.", "gap": True},
        {"say": "Thứ ba: bắt một chiếc taxi trên đường. Chiếc nào cũng được, nên dùng mạo từ ây.", "show": "p3"},
        {"en": "The trains have stopped, so we'll have to take a taxi.", "vi": "Tàu đã ngừng chạy nên chúng ta phải đi taxi.", "gap": True},
        {"say": "Thứ tư: một khả năng hay một vinh dự. Honour đọc như đã học, chữ hát không đọc, nên dùng en.", "show": "p4"},
        {"en": "There's a good chance the flight will be delayed.", "vi": "Nhiều khả năng chuyến bay sẽ bị hoãn.", "gap": True},
        {"en": "It's an honour to meet you.", "vi": "Rất vinh dự được gặp bạn.", "gap": True},
        {"say": "Những cụm này nên học thuộc như một khối, có sẵn mạo từ ây hoặc en.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "vehicle", "lines": [{"say": "Trước câu Speaking, học năm danh từ về đi lại. Từ thứ nhất: phương tiện, xe cộ. Chữ hát ở giữa không đọc."}]},
    {"kind": "word", "headword": "passenger", "lines": [{"say": "Từ thứ hai: hành khách. Câu ví dụ dùng số nhiều, vì có năm mươi người."}]},
    {"kind": "word", "headword": "journey", "lines": [{"say": "Từ thứ ba: chuyến đi, hành trình. Câu ví dụ nói chuyến đi làm mất một tiếng đồng hồ."}]},
    {"kind": "word", "headword": "fare", "lines": [{"say": "Từ thứ tư: tiền vé tàu, xe. Câu ví dụ nói về giá vé nói chung, nên dùng số nhiều."}]},
    {"kind": "word", "headword": "airport", "lines": [{"say": "Từ cuối: sân bay. Âm đầu là nguyên âm, nên dùng mạo từ en."}]},
    {"kind": "scene", "visual": "speaking_answer", "eyebrow": "IELTS Speaking Part 1", "title": "Một chiếc thì ây, nói chung thì số nhiều",
     "data": {"question": "How do you usually travel to work or school?", "question_vi": "Bạn thường đi làm hoặc đi học bằng gì?",
              "short": "By bus.", "parts": ANSWER,
              "rule": "Kể về một chiếc, nhắc lần đầu: ây hoặc en. Nói chung về một loại phương tiện: số nhiều. Nhắc lại chiếc đã nói: the."}, "lines": [
        {"say": "Giám khảo hỏi bạn thường đi làm hoặc đi học bằng gì."},
        {"en": "How do you usually travel to work or school?", "show": "q"},
        {"say": "Chỉ đáp hai chữ thì quá ngắn.", "show": "short"},
        {"say": "Câu một: trả lời thẳng, một chiếc xe buýt, nhắc lần đầu."},
        {"en": "I usually take a bus to work.", "vi": "Tôi thường đi làm bằng xe buýt.", "gap": True, "show": "q1"},
        {"say": "Câu hai: nói chung về xe buýt, nên dùng số nhiều."},
        {"en": "Buses are cheap, but they are often late.", "vi": "Xe buýt rẻ nhưng hay trễ.", "gap": True, "show": "q2"},
        {"say": "Câu ba: giới thiệu chiếc xe đạp của mình, rồi nhắc lại nó bằng đờ."},
        {"en": "I have a bike too, but the bike is quite old.", "vi": "Tôi cũng có xe đạp, nhưng chiếc xe khá cũ.", "gap": True, "show": "q3"},
        {"say": "Câu bốn: một chuyến đi cụ thể, với hai cụm quen vừa học."},
        {"en": "Last week I had to take a taxi because I had a headache.", "vi": "Tuần trước tôi phải đi taxi vì bị đau đầu.", "gap": True, "show": "q4"},
        {"say": "Kể về một chiếc, nhắc lần đầu: ây hoặc en. Nói chung về một loại phương tiện: số nhiều. Nhắc lại chiếc đã nói: đờ. Hãy viết lại bốn câu này cho đúng với chính bạn.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Một trường đại học: âm đầu giống từ you, nên dùng mạo từ ây. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ, làm bài, rồi buổi 3 để xếp câu, nghe chép và viết.", "lines": [
        {"say": "Hết phần giảng của ngày một. Bạn học các thẻ và từ trong app, làm bài, rồi sang buổi ba để xếp câu, nghe chép và viết về cách bạn đi lại mỗi ngày.", "show": "title"},
    ]},
]

RUBRIC = [
    {"criterion_vi": "Đúng đề, nội dung là của chính bạn", "max": 1, "note_vi": "Fluency and coherence"},
    {"criterion_vi": "Một chiếc, nhắc lần đầu: a / an; nói chung: số nhiều không mạo từ; nhắc lại: the", "max": 2, "note_vi": "Grammatical range"},
    {"criterion_vi": "a hay an đúng theo âm đọc; cụm quen đúng: take a taxi, have a headache, work as a…", "max": 2, "note_vi": "Grammatical accuracy"},
]


def reshape(sessions: list[dict], exercise_ids: list[str], card_of: dict[str, int]) -> list[dict]:
    """Sitting 1 teaches cards 1-2 (the four conditions, plurals for things in general) with five verbs; sitting 2
    cards 3-4 (a or an by sound, the phrases with a / an) with five nouns; the production work (build, type,
    dictation, writing) is a third sitting without a lecture."""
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
    s1["title_vi"] = "Buổi 1 · bốn điều kiện của a, nói chung thì số nhiều"
    s2["title_vi"] = "Buổi 2 · a hay an theo âm đọc, các cụm quen"
    s1["can_do_vi"] = "Sau buổi này bạn kiểm được bốn điều kiện trước khi dùng a / an và nói về một loại vật nói chung bằng số nhiều không mạo từ."
    s2["can_do_vi"] = "Sau buổi này bạn chọn đúng a hay an theo âm đọc đầu tiên và dùng đúng các cụm take a taxi, have a headache, work as a…"
    s3 = {
        "title_vi": "Buổi 3 · vận dụng: xếp câu, gõ, nghe chép, viết",
        "can_do_vi": "Sau buổi này bạn tự xếp và gõ đúng câu có a / an và số nhiều nói chung, nghe chép được câu có a / an rồi viết vài câu về cách bạn đi lại.",
        "use_vi": s1["use_vi"],
        "vocab": [],
        "check": moved,
    }
    assert set(s1["check"] + s2["check"] + moved) <= set(exercise_ids)
    return [s1, s2, s3] + rest
