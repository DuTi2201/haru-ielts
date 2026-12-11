"""Week 4 · Day 4 (build day 44): countable and uncountable nouns, quantifiers, and checking a whole paragraph. Two
lectures written by hand (lesson_audio.build_authored_lecture) and the day's sittings reshaped around them. Same format as
lecture_w4d1.py.

Sources: session 9 of the course, stages 1-3 (docs/WEEK4_PLAN.md, Day 4): the quantifiers (many + plural, much +
uncountable, a lot of / lots of for both, never "lot of"; a few / a little: few but enough; few / little: few and not
enough); the teacher's Writing advice (say what is done rather than "many" or "a lot of"; "a significant number of" when a
number must be given); uncountable nouns that look countable (news, information, knowledge, advice, luggage, fame, hair as a
mass, materials) and nouns that are always plural (clothes, jeans); another only with a singular countable noun; in "A of B",
the belongs to the head noun, and the noun after of / for takes its own article by its own meaning; "tight" and "loose"
writing in a list (in Hanoi and in Hai Phong / in Hanoi and Hai Phong: loose is not wrong, it borrows from speech); reading a
paragraph by its content before correcting it (the visitors after aliens) and the two-step check.
Corrections made before use (docs/WEEK4_PLAN.md, last section): many and much are normal in academic writing (13); "the
government of the country" is right when the country is known (14).
The day's book texts (C, Being in the news; E, Newflash!) are not read out: the lectures use other nouns.
Narration: the article the is called "mạo từ đờ" when the Vietnamese voice reads it on its own.

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-11.
"""

PRON = {
    "infrastructure": "/ˈɪnfrəstrʌktʃə(r)/",
    "accommodation": "/əˌkɒməˈdeɪʃn/",
    "freight": "/freɪt/",
    "equipment": "/ɪˈkwɪpmənt/",
    "safety": "/ˈseɪfti/",
    "regulate": "/ˈreɡjuleɪt/",
    "curb": "/kɜːb/",
    "restrict": "/rɪˈstrɪkt/",
    "maintain": "/meɪnˈteɪn/",
    "upgrade": "/ˌʌpˈɡreɪd/",
}

NOTES = {
    "infrastructure": "Đường sá, cầu, đường sắt, sân bay của một nơi. Thường không đếm được: transport infrastructure.",
    "accommodation": "Kiểu Anh: không đếm được (find accommodation). Kiểu Mỹ hay dùng số nhiều: accommodations.",
    "freight": "Hàng hóa được chở bằng tàu, xe, máy bay. Không đếm được: rail freight, freight costs.",
    "equipment": "Không đếm được: a piece of equipment, không viết equipments.",
    "safety": "road safety: an toàn giao thông. Tính từ: safe.",
    "regulate": "Quản lý bằng quy định. Danh từ: regulation (đếm được: new regulations).",
    "curb": "curb something: kiềm chế, không cho tăng thêm. Dùng nhiều trong Writing: curb pollution, curb traffic.",
    "restrict": "restrict something / restrict something to…: giới hạn. Danh từ: restriction.",
    "maintain": "maintain roads / a car: bảo dưỡng. Danh từ: maintenance (không đếm được).",
    "upgrade": "Động từ nhấn âm thứ hai; danh từ an upgrade nhấn âm đầu.",
}

S1_WORDS = ["infrastructure", "accommodation", "freight", "equipment", "safety"]
S2_WORDS = ["regulate", "curb", "restrict", "maintain", "upgrade"]

QUANT = [
    {"key": "q1", "head": "many", "en": "There are many cars on this road.", "vi": "+ danh từ số nhiều"},
    {"key": "q2", "head": "much", "en": "We don't have much time.", "vi": "+ danh từ không đếm được"},
    {"key": "q3", "head": "a lot of / lots of", "en": "a lot of cars, a lot of traffic", "vi": "Cả hai loại; không viết lot of"},
]

ENOUGH = [
    {"key": "f1", "icon": "checklist", "head": "Một vài: tích cực", "en": "We have a few seats left.", "vi": "Vẫn còn vài chỗ."},
    {"key": "f2", "icon": "fail_x", "head": "Rất ít: tiêu cực", "en": "We have few seats left.", "vi": "Gần như hết chỗ."},
    {"key": "f3", "icon": "drop", "head": "Không đếm được", "en": "There is a little petrol in the tank.", "vi": "a little: vẫn còn một ít. little: gần như hết."},
]

UNCOUNT = [
    {"key": "u1", "head": "Không đếm được", "en": "The information was very useful.", "vi": "Không a, không s, động từ số ít."},
    {"key": "u2", "head": "Muốn đếm thì mượn đơn vị", "en": "a piece of advice, two pieces of luggage", "vi": "advice, luggage, equipment"},
    {"key": "u3", "head": "Luôn số nhiều", "en": "My trousers are too long.", "vi": "clothes, trousers, scissors"},
    {"key": "u4", "head": "another hay more", "en": "Can I have another ticket? Do you have any more information?", "vi": "another + số ít đếm được"},
]

OF_FOR = [
    {"key": "o1", "head": "Khái niệm chung", "en": "The cost of petrol keeps rising.", "vi": "Xăng nói chung: không mạo từ."},
    {"key": "o2", "head": "Đã xác định", "en": "The population of the city has doubled.", "vi": "Thành phố đang nói tới: the."},
    {"key": "o3", "head": "Khái niệm chung", "en": "There is a growing need for safety on the roads.", "vi": "An toàn nói chung: không mạo từ."},
]

TIGHT = [
    {"key": "t1", "head": "Lược", "en": "in Hanoi and Hai Phong; of a car or bus", "vi": "Đúng, kể cả trong văn học thuật."},
    {"key": "t2", "head": "Lặp lại", "en": "in Hanoi and in Hai Phong; a car or an old bus", "vi": "Khi cần rõ nghĩa, nhấn mạnh, hoặc hai danh từ cần mạo từ khác nhau."},
]

CHECK = [
    {"key": "c1", "head": "Bước 1", "en": "The luggage was heavy, so we took a taxi.", "vi": "Đếm được hay không? Động từ khớp chưa?"},
    {"key": "c2", "head": "Bước 2 · câu trước", "en": "Two strangers got off the train.", "vi": "Danh từ mới: chưa xác định."},
    {"key": "c3", "head": "Bước 2 · câu sau", "en": "Everyone watched the visitors carefully.", "vi": "Chính hai người lạ ấy: the đúng, đừng sửa."},
]

ANSWER = [
    {"key": "a1", "role": "Trả lời thẳng", "tense": "không mạo từ", "en": "I think governments should spend more on public transport.", "vi": "Tôi nghĩ chính phủ nên chi nhiều hơn cho giao thông công cộng."},
    {"key": "a2", "role": "Không đếm được", "tense": "traffic", "en": "Building new roads often brings more traffic, not less.", "vi": "Làm thêm đường thường kéo theo nhiều xe hơn, chứ không ít đi."},
    {"key": "a3", "role": "the … of …", "tense": "much of", "en": "The number of buses in my city is too small, and much of the equipment is old.", "vi": "Số xe buýt ở thành phố tôi quá ít, và phần lớn thiết bị đã cũ."},
    {"key": "a4", "role": "Nói cụ thể", "tense": "a large number of", "en": "A modern railway would move a large number of people quickly.", "vi": "Một tuyến đường sắt hiện đại sẽ chở được rất nhiều người một cách nhanh chóng."},
]

SITTING_1 = [
    {"kind": "title", "hook": "Còn ít xăng: a little petrol hay little petrol?", "lines": [
        {"say": "Bạn nhìn đồng hồ xăng. Vẫn còn một ít, hay gần như hết rồi? Tiếng Việt nói chung một chữ ít. Tiếng Anh tách thành hai cách nói, một tích cực, một tiêu cực.", "show": "hook"},
        {"say": "Buổi này học các từ chỉ lượng, rồi những danh từ trông như đếm được mà thật ra không đếm được."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Công thức", "title": "Nhiều: many, much, a lot of",
     "data": {"cols": ["Từ", "Ví dụ", "Đi với"], "rows": QUANT,
              "rule": "many với danh từ số nhiều; much với danh từ không đếm được; a lot of với cả hai. Không có dạng lot of."}, "lines": [
        {"say": "Muốn nói nhiều, trước hết hỏi danh từ đếm được hay không. Ô tô đếm được, số nhiều: dùng many.", "show": "q1"},
        {"en": "There are many cars on this road.", "vi": "Đường này có nhiều ô tô.", "gap": True},
        {"say": "Thời gian không đếm được: dùng much, thường trong câu phủ định hoặc câu hỏi.", "show": "q2"},
        {"en": "We don't have much time.", "vi": "Chúng ta không có nhiều thời gian.", "gap": True},
        {"say": "Cụm lot of, có mạo từ ây đứng trước, dùng được cho cả hai loại, nên rất hay gặp trong văn nói. Lỗi hay gặp là bỏ mất mạo từ ây ở đầu. Chỉ có hai dạng đúng: có mạo từ ây đứng trước, hoặc viết lots of.", "show": "q3"},
        {"say": "Many cho số nhiều, much cho không đếm được, cụm lot of có mạo từ ây cho cả hai.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Ranh giới", "title": "Một vài, hay gần như không",
     "data": {"rows": ENOUGH, "rule": "a few, a little: một vài, một ít (nghĩa tích cực). few, little: rất ít, gần như không (nghĩa tiêu cực). few đi với đếm được, little với không đếm được."}, "lines": [
        {"say": "Trên xe vẫn còn vài chỗ: nghĩa tích cực, dùng few có mạo từ ây đứng trước.", "show": "f1"},
        {"en": "We have a few seats left.", "vi": "Chúng tôi vẫn còn vài chỗ.", "gap": True},
        {"say": "Bỏ mạo từ ây đi, nghĩa đổi hẳn: còn rất ít chỗ, gần như hết. Nghĩa tiêu cực.", "show": "f2"},
        {"en": "We have few seats left.", "vi": "Chúng tôi còn rất ít chỗ.", "gap": True},
        {"say": "Với danh từ không đếm được như xăng, cặp tương ứng là little, có hoặc không có mạo từ ây. Vẫn còn một ít xăng thì có mạo từ ây; gần như hết thì bỏ đi.", "show": "f3"},
        {"en": "There is a little petrol in the tank.", "vi": "Trong bình còn một ít xăng.", "gap": True},
        {"en": "There is little petrol in the tank.", "vi": "Trong bình còn rất ít xăng.", "gap": True, "recap": False},
        {"say": "Có mạo từ ây: một vài, nghĩa tích cực. Không có: rất ít, gần như không, nghĩa tiêu cực. Khi nói hằng ngày, người bản xứ dùng dạng có mạo từ ây nhiều hơn hẳn.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Danh từ đặc biệt", "title": "Trông như đếm được, mà không đếm được",
     "data": {"cols": ["Nhóm", "Ví dụ", "Ghi nhớ"], "rows": UNCOUNT,
              "rule": "information, advice, luggage, equipment, news: không a / an, không thêm s, động từ số ít. clothes, trousers: luôn số nhiều. another chỉ đi với số ít đếm được."}, "lines": [
        {"say": "Thông tin, lời khuyên, kiến thức, hành lý, thiết bị: trong tiếng Việt ta đếm được, nhưng trong tiếng Anh thì không. Không có mạo từ ây, không thêm đuôi ét, động từ chia số ít.", "show": "u1"},
        {"en": "The information was very useful.", "vi": "Thông tin đó rất hữu ích.", "gap": True},
        {"say": "Chữ news có đuôi ét, nhưng vẫn không đếm được, động từ số ít. Muốn đếm những danh từ này, hãy mượn đơn vị: một lời khuyên, hai kiện hành lý.", "show": "u2"},
        {"en": "Can you give me some advice?", "vi": "Bạn cho tôi vài lời khuyên được không?", "gap": True},
        {"say": "Ngược lại, quần áo và quần dài luôn ở số nhiều; quần dài số nhiều vì có hai ống. Động từ chia số nhiều.", "show": "u3"},
        {"en": "My trousers are too long.", "vi": "Quần của tôi dài quá.", "gap": True},
        {"say": "Cuối cùng, chữ another nghĩa là thêm một cái nữa, nên thường đi với danh từ đếm được số ít; riêng cụm có con số thì vẫn dùng được, như thêm hai ngày nữa. Với danh từ không đếm được, dùng more.", "show": "u4"},
        {"en": "Can I have another ticket?", "vi": "Cho tôi thêm một vé nữa được không?", "gap": True},
        {"en": "Do you have any more information?", "vi": "Bạn có thêm thông tin nào không?", "gap": True},
        {"say": "Gặp một danh từ lạ, đừng đoán theo tiếng Việt. Tra từ điển: nếu ghi không đếm được, thì không có mạo từ ây, không thêm đuôi ét.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "infrastructure", "lines": [{"say": "Năm danh từ của buổi này đều dùng không đếm được trong câu ví dụ. Từ thứ nhất: cơ sở hạ tầng."}]},
    {"kind": "word", "headword": "accommodation", "lines": [{"say": "Từ thứ hai: chỗ ở. Người Anh dùng không đếm được."}]},
    {"kind": "word", "headword": "freight", "lines": [{"say": "Từ thứ ba: hàng hóa được vận chuyển. Âm cuối là âm tờ, chữ gờ hát không đọc."}]},
    {"kind": "word", "headword": "equipment", "lines": [{"say": "Từ thứ tư: thiết bị. Không bao giờ thêm đuôi ét; muốn đếm thì nói một món thiết bị."}]},
    {"kind": "word", "headword": "safety", "lines": [{"say": "Từ cuối: sự an toàn. An toàn giao thông là chủ đề rất hay gặp trong bài viết."}]},
    {"kind": "recap", "lines": [
        {"say": "Vẫn còn một ít xăng: little có mạo từ ây. Gần như hết: little không có mạo từ. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ của buổi này, rồi làm bài.", "lines": [
        {"say": "Hết buổi một. Bạn học các thẻ và từ trong app, rồi làm bài. Buổi hai học danh từ sau giới từ of, cách viết chặt, rồi hai bước soát lỗi cả một đoạn văn.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "the cost of petrol: có cần thêm the trước petrol không?", "lines": [
        {"say": "Bạn viết: giá xăng liên tục tăng. Chữ giá có đờ đứng trước. Vậy chữ xăng phía sau có cần đờ không?", "show": "hook"},
        {"say": "Buổi này học cách chọn mạo từ cho danh từ đứng sau of và for, cách viết chặt, rồi hai bước soát lỗi cả một đoạn văn."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Danh từ sau of, for", "title": "Mỗi danh từ tự chọn mạo từ",
     "data": {"cols": ["Danh từ sau", "Ví dụ", "Vì sao"], "rows": OF_FOR,
              "rule": "the đứng trước danh từ chính. Danh từ sau of, for chọn mạo từ theo nghĩa của chính nó."}, "lines": [
        {"say": "Trong cụm giá của xăng, mạo từ đờ thuộc về chữ giá: giá của thứ đang nói tới. Còn xăng là xăng nói chung, nên không có mạo từ.", "show": "o1"},
        {"en": "The cost of petrol keeps rising.", "vi": "Giá xăng liên tục tăng.", "gap": True},
        {"say": "Nhưng nếu danh từ phía sau đã được xác định, nó có đờ của riêng nó. Dân số của thành phố mà ta đang nói tới.", "show": "o2"},
        {"en": "The population of the city has doubled.", "vi": "Dân số thành phố đã tăng gấp đôi.", "gap": True},
        {"say": "Với for cũng vậy: nhu cầu về an toàn, an toàn nói chung.", "show": "o3"},
        {"en": "There is a growing need for safety on the roads.", "vi": "Nhu cầu an toàn trên đường ngày càng lớn.", "gap": True},
        {"say": "Đừng thêm đờ theo quán tính. Đờ đứng trước danh từ chính không bắt danh từ phía sau cũng phải có đờ. Xét riêng từng danh từ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Văn phong", "title": "Lược hay lặp lại trong phép liệt kê",
     "data": {"cols": ["Cách viết", "Ví dụ", "Nghĩa là"], "rows": TIGHT, "rule": "Cả hai dạng đều đúng. Lặp lại giới từ, mạo từ khi bỏ đi sẽ gây hiểu nhầm, hoặc khi hai danh từ cần mạo từ khác nhau."}, "lines": [
        {"say": "Khi liệt kê hai nơi, bạn có thể lặp giới từ, hoặc lược bớt. Cả hai đều đúng, kể cả trong bài viết học thuật.", "show": "t1"},
        {"en": "Traffic is heavy in Hanoi and in Hai Phong.", "vi": "Giao thông đông đúc ở Hà Nội và ở Hải Phòng.", "gap": True},
        {"say": "Lặp lại khi cần rõ nghĩa hay nhấn mạnh. Bắt buộc lặp khi hai danh từ cần mạo từ khác nhau: một chiếc ô tô, hay một chiếc xe buýt cũ, mạo từ thứ hai phải là en.", "show": "t2"},
        {"say": "Lược là cách viết gọn; lặp lại là cách viết rõ. Chọn theo nghĩa, không theo quy tắc cứng.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Quy trình", "title": "Hai bước soát lỗi cả một đoạn",
     "data": {"cols": ["Bước", "Câu", "Hỏi gì"], "rows": CHECK,
              "rule": "Bước một: đếm được hay không, động từ khớp chưa. Bước hai: đọc lại mạch nội dung trước khi sửa một mạo từ."}, "lines": [
        {"say": "Khi soát lỗi một đoạn văn, đi hai bước. Bước một: từng danh từ đếm được hay không, có mạo từ ây và đuôi ét đúng chưa, động từ có khớp không.", "show": "c1"},
        {"en": "The luggage was heavy, so we took a taxi.", "vi": "Hành lý nặng nên chúng tôi đi taxi.", "gap": True},
        {"say": "Bước hai: đọc lại cả đoạn theo nội dung. Câu trước giới thiệu hai người lạ.", "show": "c2"},
        {"en": "Two strangers got off the train.", "vi": "Hai người lạ xuống tàu.", "gap": True},
        {"say": "Câu sau gọi họ là hai vị khách, có đờ. Nếu chỉ soi từng cụm, bạn có thể bỏ đờ đi. Đọc theo mạch thì thấy đờ đúng: chính là hai người lạ vừa nhắc.", "show": "c3"},
        {"en": "Everyone watched the visitors carefully.", "vi": "Ai cũng quan sát hai vị khách thật kỹ.", "gap": True},
        {"say": "Soát lỗi theo nội dung, không soi từng cụm một cách máy móc. Chữ đúng ngữ cảnh thì đừng sửa.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "regulate", "lines": [{"say": "Trước phần viết, học năm động từ cho bài viết về chính sách giao thông. Từ thứ nhất: điều tiết bằng quy định."}]},
    {"kind": "word", "headword": "curb", "lines": [{"say": "Từ thứ hai: kiềm chế, không cho tăng thêm. Rất hợp với ô nhiễm, tai nạn, ùn tắc."}]},
    {"kind": "word", "headword": "restrict", "lines": [{"say": "Từ thứ ba: hạn chế, giới hạn."}]},
    {"kind": "word", "headword": "maintain", "lines": [{"say": "Từ thứ tư: bảo dưỡng, duy trì. Danh từ của nó không đếm được."}]},
    {"kind": "word", "headword": "upgrade", "lines": [{"say": "Từ cuối: nâng cấp. Khi là động từ, trọng âm rơi vào âm tiết thứ hai."}]},
    {"kind": "scene", "visual": "speaking_answer", "eyebrow": "IELTS Writing Task 2", "title": "Nói cụ thể, đúng loại danh từ",
     "data": {"question": "Should governments spend more on roads or on public transport?", "question_vi": "Chính phủ nên chi nhiều hơn cho đường sá hay cho giao thông công cộng?",
              "short": "Public transport.", "parts": ANSWER,
              "rule": "Danh từ không đếm được: không a / an, không s. the thuộc danh từ chính. Nói cụ thể việc gì, bao nhiêu, thay cho many chung chung."}, "lines": [
        {"say": "Đề bài hỏi chính phủ nên chi nhiều hơn cho đường sá hay cho giao thông công cộng."},
        {"en": "Should governments spend more on roads or on public transport?", "show": "q"},
        {"say": "Chỉ đáp một cụm thì quá ngắn.", "show": "short"},
        {"say": "Câu một: nêu quan điểm. Giao thông công cộng là khái niệm chung, không có mạo từ."},
        {"en": "I think governments should spend more on public transport.", "vi": "Tôi nghĩ chính phủ nên chi nhiều hơn cho giao thông công cộng.", "gap": True, "show": "a1"},
        {"say": "Câu hai: giao thông, danh từ không đếm được, không có đuôi ét."},
        {"en": "Building new roads often brings more traffic, not less.", "vi": "Làm thêm đường thường kéo theo nhiều xe hơn, chứ không ít đi.", "gap": True, "show": "a2"},
        {"say": "Câu ba: đờ thuộc về chữ số lượng; thiết bị không đếm được, nên dùng much."},
        {"en": "The number of buses in my city is too small, and much of the equipment is old.", "vi": "Số xe buýt ở thành phố tôi quá ít, và phần lớn thiết bị đã cũ.", "gap": True, "show": "a3"},
        {"say": "Câu bốn: thay vì nói chung chung là nhiều, nói rõ việc gì sẽ xảy ra."},
        {"en": "A modern railway would move a large number of people quickly.", "vi": "Một tuyến đường sắt hiện đại sẽ chở được rất nhiều người một cách nhanh chóng.", "gap": True, "show": "a4"},
        {"say": "Viết xong, đọc lại hai lượt: lượt một soát danh từ và động từ, lượt hai đọc theo mạch. Hãy viết đoạn của chính bạn theo cách này.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giá xăng: đờ thuộc chữ giá, xăng nói chung không có mạo từ. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ, làm bài, rồi buổi 3 để xếp câu, nghe chép và viết.", "lines": [
        {"say": "Hết phần giảng của ngày bốn. Bạn học các thẻ và từ trong app, làm hai bài của sách, rồi sang buổi ba để xếp câu, nghe chép và viết một đoạn về giao thông.", "show": "title"},
    ]},
]

RUBRIC = [
    {"criterion_vi": "Đúng đề, nêu rõ quan điểm và lý do", "max": 1, "note_vi": "Task response"},
    {"criterion_vi": "Lượng từ đúng loại danh từ; danh từ không đếm được không có a, không có s", "max": 2, "note_vi": "Grammatical accuracy"},
    {"criterion_vi": "the + danh từ + of + danh từ đúng; nói cụ thể thay cho many, a lot of chung chung", "max": 2, "note_vi": "Grammatical range and lexical resource"},
]


def reshape(sessions: list[dict], exercise_ids: list[str], card_of: dict[str, int]) -> list[dict]:
    """Sitting 1 teaches cards 1-2 (quantifiers; uncountable and always-plural nouns) with five nouns; sitting 2 cards 3-4
    (nouns after of / for and tight writing; the two-step check) with five verbs; the production work is a third sitting
    without a lecture."""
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
    s1["title_vi"] = "Buổi 1 · lượng từ, danh từ không đếm được và luôn số nhiều"
    s2["title_vi"] = "Buổi 2 · danh từ sau of, viết chặt, hai bước soát lỗi"
    s1["can_do_vi"] = "Sau buổi này bạn chọn đúng many, much, a lot of, (a) few, (a) little, và không viết informations, advices, luggages."
    s2["can_do_vi"] = "Sau buổi này bạn chọn mạo từ cho danh từ sau of, for, giữ phép liệt kê chặt, và soát lỗi một đoạn văn theo hai bước."
    s3 = {
        "title_vi": "Buổi 3 · vận dụng: xếp câu, gõ, nghe chép, viết",
        "can_do_vi": "Sau buổi này bạn tự xếp và gõ đúng câu có lượng từ và danh từ không đếm được, rồi viết một đoạn về chi tiêu cho giao thông và tự soát theo hai bước.",
        "use_vi": s1["use_vi"],
        "vocab": [],
        "check": moved,
    }
    assert set(s1["check"] + s2["check"] + moved) <= set(exercise_ids)
    return [s1, s2, s3] + rest
