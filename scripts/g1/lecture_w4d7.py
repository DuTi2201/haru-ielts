"""Week 4 · Day 7 (build day 47): listening again, "Transport survey" (Part 1, notes), with new questions. Three lectures
written by hand (lesson_audio.build_authored_lecture): one short vocabulary sitting (six words of the recording, with
countable and uncountable nouns), one before listening (the order of the talk, notes that say the answer in other words,
the one-word limit and the article printed in the note, three traps) and one after listening (each note against the line
of the recording, then the articles and the tenses of the recording). vocab_day() gives the vocabulary sitting its lecture
(reshape); finish() builds the order of the day.

The examples of the vocabulary sitting and of the lecture before listening are invented and are not the notes of the
recording, so that no answer is given away (docs/WEEK4_PLAN.md, day 7). No teacher, book or page is named on the slides or
in the narration.

Pronunciations: British English as in Oxford Learner's Dictionaries, written from the dictionary's conventions on
2026-12-14; the dictionary page could not be opened from this session, so read them against it again before release.
"""

PRON = {
    "dentist": "/ˈdentɪst/",
    "check-up": "/ˈtʃek ʌp/",
    "comment": "/ˈkɒment/",
    "floor": "/flɔː(r)/",
    "hall": "/hɔːl/",
    "keen": "/kiːn/",
}

NOTES = {
    "dentist": "Danh từ đếm được: a dentist, two dentists. Đi khám răng là go to the dentist, luôn có the, như go to the doctor.",
    "check-up": "Danh từ đếm được, viết có gạch nối: a check-up. Động từ cùng gốc là check (kiểm tra).",
    "comment": "Danh từ đếm được: a comment, any comments. Cũng là động từ: comment on something (nhận xét về điều gì).",
    "floor": "Tầng của tòa nhà đi với on và số thứ tự: on the second floor. Cũng có nghĩa là sàn nhà.",
    "hall": "Hành lang hoặc sảnh ngay cửa vào nhà, căn hộ. Một nghĩa khác: hội trường lớn (a concert hall).",
    "keen": "Tính từ, hay dùng với on: keen on + danh từ hoặc động từ -ing. Not keen on = không thích lắm.",
}

# ============================================================ the vocabulary sitting

COUNT = [
    {"key": "c1", "head": "a check-up", "en": "countable", "vi": "Một lần khám: có mạo từ, có dạng số nhiều."},
    {"key": "c2", "head": "any comments", "en": "countable · plural", "vi": "Hỏi có góp ý gì không: dùng số nhiều."},
    {"key": "c3", "head": "traffic", "en": "uncountable", "vi": "Xe cộ nói chung: không có mạo từ không xác định, không thêm -s."},
    {"key": "c4", "head": "luggage", "en": "uncountable", "vi": "Hành lý: muốn đếm thì nói a bag, two suitcases."},
]

SITTING_1 = [
    {"kind": "title", "hook": "Bạn đi khám răng định kỳ bao lâu một lần?", "lines": [
        {"say": "Bạn đi khám răng định kỳ bao lâu một lần? Bạn sống ở tầng mấy?", "show": "hook"},
        {"say": "Sáu từ của buổi này đều có trong bài nghe hôm nay. Bạn đã nghe bài này ở tuần đầu; lần này nghe lại với câu hỏi mới."},
    ]},
    {"kind": "word", "headword": "dentist", "lines": [
        {"say": "Nha sĩ. Đi khám răng là một cụm cố định, luôn có mạo từ the đứng trước nha sĩ."},
        {"en": "I go to the dentist twice a year.", "vi": "Tôi đi khám nha sĩ mỗi năm hai lần.", "gap": True},
    ]},
    {"kind": "word", "headword": "check-up", "lines": [
        {"say": "Lần khám định kỳ, khi không có bệnh gì. Danh từ này đếm được, nên một lần khám có mạo từ không xác định đứng trước."},
        {"en": "The doctor said it was just a check-up.", "vi": "Bác sĩ nói đó chỉ là một lần khám định kỳ.", "gap": True},
    ]},
    {"kind": "word", "headword": "comment", "lines": [
        {"say": "Lời nhận xét, lời góp ý. Cũng đếm được: khi hỏi ai đó có góp ý gì không, người ta dùng dạng số nhiều."},
        {"en": "Do you have any comments about the new timetable?", "vi": "Bạn có góp ý gì về lịch chạy xe mới không?", "gap": True},
    ]},
    {"kind": "word", "headword": "floor", "lines": [
        {"say": "Tầng của một tòa nhà. Đi với giới từ on, mạo từ the và số thứ tự: tầng hai, tầng ba."},
        {"en": "Our office is on the third floor.", "vi": "Văn phòng chúng tôi ở tầng ba.", "gap": True},
    ]},
    {"kind": "word", "headword": "hall", "lines": [
        {"say": "Hành lang, hoặc sảnh ngay cửa vào của một căn hộ. Đồ không có chỗ cất thì hay phải để ở đây."},
        {"en": "Please leave your shoes in the hall.", "vi": "Vui lòng để giày ở hành lang.", "gap": True},
    ]},
    {"kind": "word", "headword": "keen", "lines": [
        {"say": "Tính từ: thích, hăng hái. Hay đi với giới từ on, rồi một danh từ hoặc một động từ thêm đuôi ing. Thêm not ở trước là không thích lắm."},
        {"en": "My brother is very keen on football.", "vi": "Anh trai tôi rất thích bóng đá.", "gap": True},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Đếm được hay không", "title": "Danh từ trong bài nghe: đếm được hay không",
     "data": {"cols": ["Từ", "Loại", "Cách dùng"], "rows": COUNT,
              "rule": "Danh từ đếm được ở số ít cần mạo từ. Danh từ không đếm được thì không có mạo từ không xác định, không thêm -s."}, "lines": [
        {"say": "Tuần này ta học mạo từ và danh từ đếm được. Bài nghe hôm nay có cả hai loại. Lần khám định kỳ đếm được: một lần, hai lần.", "show": "c1"},
        {"say": "Lời góp ý cũng đếm được. Hỏi có góp ý gì không thì dùng số nhiều.", "show": "c2"},
        {"say": "Còn xe cộ trên đường thì không đếm được: không có mạo từ không xác định, không thêm đuôi số nhiều.", "show": "c3"},
        {"say": "Hành lý cũng vậy. Muốn đếm thì đếm cái túi, cái va li.", "show": "c4"},
        {"say": "Khi nghe, để ý danh từ có đuôi số nhiều hay không. Khi chép đáp án, giữ đúng như vậy: danh từ không đếm được thì không bao giờ thêm đuôi số nhiều.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: chuẩn bị trước khi nghe, rồi nghe bài.", "lines": [
        {"say": "Hết buổi từ. Buổi sau là ba việc cần chuẩn bị trước khi nghe lại, rồi bạn nghe bài với mười ghi chú mới.", "show": "title"},
    ]},
]

# ============================================================ lecture 1: before listening

SITUATION = [
    {"key": "p1", "icon": "discuss", "label": "Cuộc khảo sát", "kind": "bg", "en": "A man asks a woman questions for a transport survey.", "vi": "Một người đàn ông hỏi một phụ nữ cho cuộc khảo sát giao thông."},
    {"key": "p2", "icon": "checklist", "label": "Thông tin", "kind": "event", "en": "First, where she lives and the date.", "vi": "Nơi cô sống và ngày hôm nay."},
    {"key": "p3", "icon": "star", "label": "Chuyến đi", "kind": "chain", "en": "Then, why she came today and how the bus was.", "vi": "Vì sao hôm nay cô đến, xe buýt thế nào."},
    {"key": "p4", "icon": "roadmap", "label": "Ô tô, xe đạp", "kind": "chain", "en": "Last, how she uses a car, and bikes.", "vi": "Cô dùng ô tô thế nào, còn xe đạp thì sao."},
]
PARAPHRASE = [
    {"key": "r1", "head": "Main purpose", "en": "the main reason", "vi": "mục đích chính = lý do chính"},
    {"key": "r2", "head": "Gave up", "en": "stopped", "vi": "bỏ một thói quen = thôi, ngừng"},
    {"key": "r3", "head": "Mostly", "en": "mainly", "vi": "phần lớn, chủ yếu"},
    {"key": "r4", "head": "Avoids", "en": "isn't keen on", "vi": "tránh = không thích lắm"},
]
LIMIT = [
    {"key": "g1", "head": "Visit to the ( )", "en": "optician", "vi": "the đã in sẵn: chỉ viết một từ."},
    {"key": "g2", "head": "Problem: too much ( )", "en": "traffic", "vi": "too much đi với danh từ không đếm được: không thêm -s."},
    {"key": "g3", "head": "Travels to work by ( )", "en": "train", "vi": "by + phương tiện: không có mạo từ."},
    {"key": "g4", "head": "ONE WORD AND/OR A NUMBER", "en": "the optician = 2 words", "vi": "Thừa một mạo từ là sai, dù đúng ý."},
]
TRAPS = [
    {"key": "x1", "wrong": "Monday", "right": "Tuesday", "why": "Người nói đoán một ngày rồi được sửa lại. Chốt theo câu cuối."},
    {"key": "x2", "wrong": "cheap", "right": "crowded", "why": "Lời khen đứng trước but; lời phàn nàn đứng sau but."},
    {"key": "x3", "wrong": "school", "right": "work", "why": "Người nói kể việc của người khác trong nhà. Ghi chú hỏi về chính người được phỏng vấn."},
]

PRE = [
    {"kind": "title", "hook": "Bạn đã nghe bài này rồi. Với câu hỏi mới, bạn có còn làm đúng không?", "lines": [
        {"say": "Bạn đã nghe bài này ở tuần đầu. Với câu hỏi mới, bạn có còn làm đúng không?", "show": "hook"},
        {"say": "Nhớ đáp án cũ chưa đủ, vì lần này ghi chú nói lại đáp án bằng chữ khác. Trước khi nghe, ta chuẩn bị ba việc."},
    ]},
    {"kind": "scene", "visual": "story_strip", "eyebrow": "Tình huống", "title": "Một cuộc khảo sát về đi lại",
     "data": {"frame": "strip", "panels": SITUATION, "rule": "Ghi chú đi theo thứ tự của cuộc trò chuyện: biết bài đang ở phần nào là biết sắp nghe gì."}, "lines": [
        {"say": "Một người đàn ông dừng một phụ nữ trên phố để hỏi cho cuộc khảo sát về giao thông.", "show": "p1"},
        {"say": "Đầu tiên là thông tin của cô: cô sống ở đâu, hôm nay là ngày nào.", "show": "p2"},
        {"say": "Tiếp theo là chuyến đi hôm nay: vì sao cô vào thành phố, xe buýt chạy thế nào.", "show": "p3"},
        {"say": "Cuối cùng là ô tô và xe đạp: cô dùng ô tô để làm gì, còn xe đạp thì sao.", "show": "p4"},
        {"say": "Mười ghi chú đi đúng theo thứ tự này. Biết bài đang ở phần nào là biết sắp phải nghe gì.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Việc thứ nhất", "title": "Đọc ghi chú trước: chữ của ghi chú, chữ của bài nghe",
     "data": {"cols": ["Ghi chú viết", "Bài nghe có thể nói", "Nghĩa"], "rows": PARAPHRASE,
              "rule": "Đọc ghi chú trước, đoán xem người nói sẽ dùng chữ nào thay cho chữ của ghi chú."}, "lines": [
        {"say": "Ghi chú mới hiếm khi dùng đúng chữ của người nói. Ghi chú viết mục đích chính; người nói thường nói lý do chính.", "show": "r1"},
        {"en": "What was the main reason for your trip?"},
        {"say": "Ghi chú viết bỏ một thói quen; người nói có thể nói thôi, ngừng làm việc đó.", "show": "r2"},
        {"say": "Ghi chú viết phần lớn; người nói có thể dùng một từ khác cùng nghĩa là chủ yếu.", "show": "r3"},
        {"say": "Ghi chú viết tránh; người nói có thể nói mình không thích lắm.", "show": "r4"},
        {"en": "I'm not keen on driving at night."},
        {"say": "Vậy khi đọc ghi chú trước, hãy đoán xem người nói sẽ dùng chữ nào thay cho chữ của ghi chú. Tai sẽ bắt được cách nói lại nhanh hơn.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Việc thứ hai", "title": "Một từ và mạo từ đã in sẵn",
     "data": {"cols": ["Ghi chú", "Viết", "Vì sao"], "rows": LIMIT,
              "rule": "Nhìn chữ in sẵn quanh chỗ trống: mạo từ đã có thì không viết lại; đề cho một từ thì chỉ viết một từ."}, "lines": [
        {"say": "Đề này giới hạn một từ và, hoặc, một con số. Nhìn ví dụ tự đặt sau: chỗ trống đứng sau mạo từ the đã in sẵn. Bạn chỉ viết một từ.", "show": "g1"},
        {"say": "Chỗ trống sau too much cần một danh từ không đếm được, nên không thêm đuôi số nhiều.", "show": "g2"},
        {"say": "Sau giới từ by, phương tiện đi lại không có mạo từ.", "show": "g3"},
        {"say": "Viết thêm mạo từ là thành hai từ, bị chấm sai dù đúng ý. Có đề cho phép hai từ; đề này thì không.", "show": "g4"},
        {"say": "Nhìn chữ in sẵn quanh chỗ trống: mạo từ đã có thì không viết lại; đề cho một từ thì chỉ viết một từ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "fix_pairs", "eyebrow": "Việc thứ ba", "title": "Ba bẫy của bài này",
     "data": {"rows": TRAPS, "rule": "Nghe hết lượt thoại rồi mới chốt: theo câu cuối, theo vế sau but, đúng người được hỏi."}, "lines": [
        {"say": "Bẫy thứ nhất: một người đoán sai, người kia sửa lại.", "show": "x1"},
        {"en": "Your appointment is on Monday, isn't it? No, sorry, it's Tuesday."},
        {"say": "Ghi chú lấy điều được xác nhận ở cuối, không phải điều được đoán ở đầu.", "show": "x1"},
        {"say": "Bẫy thứ hai: một lời khen đứng trước but, lời phàn nàn đứng sau.", "show": "x2"},
        {"en": "The train is cheap, but this week it was crowded."},
        {"say": "Bẫy thứ ba: người nói kể việc của một người khác trong nhà. Ghi chú hỏi về chính người được phỏng vấn.", "show": "x3"},
        {"en": "My son takes the car to school. I only use it for work."},
        {"say": "Nghe hết lượt thoại rồi mới chốt: theo câu cuối, theo vế sau but, đúng người được hỏi.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: nghe bài và chọn đáp án cho mười ghi chú mới.", "lines": [
        {"say": "Hết phần chuẩn bị. Bây giờ bạn nghe bài: đọc ghi chú trước, nghe lại bao nhiêu lần cũng được, rồi mới xem lời giải. Sau đó gõ lại mười đáp án.", "show": "title"},
    ]},
]

# ============================================================ lecture 2: after listening

KEY_1 = [
    {"key": "k1", "head": "1", "en": "your postcode · DW30 7YZ", "vi": "code for her home address → DW30 7YZ"},
    {"key": "k2", "head": "2", "en": "the 24th of April · you're right", "vi": "ngày cô đoán là 25, rồi tự sửa → 24th April"},
    {"key": "k3", "head": "3", "en": "the main reason … the dentist", "vi": "main purpose = main reason → dentist"},
    {"key": "k4", "head": "4", "en": "parking was so difficult to find", "vi": "gave up = stopped → parking"},
]
KEY_2 = [
    {"key": "j1", "head": "5", "en": "C-L-A-X-B-Y", "vi": "tên phố được đánh vần → Claxby"},
    {"key": "j2", "head": "6", "en": "but this morning it was late", "vi": "phàn nàn sau but → late"},
    {"key": "j3", "head": "7", "en": "in town in the evening", "vi": "the đã in sẵn → evening"},
]
KEY_3 = [
    {"key": "n1", "head": "8", "en": "mainly just to go to the supermarket", "vi": "mostly = mainly → supermarket"},
    {"key": "n2", "head": "9", "en": "not keen on cycling … all the pollution", "vi": "avoids = not keen on → pollution"},
    {"key": "n3", "head": "10", "en": "it doesn't have any storage", "vi": "has no = doesn't have any → storage"},
]
ARTICLES = [
    {"key": "a1", "head": "by bus", "en": "no article", "vi": "by + phương tiện: không mạo từ."},
    {"key": "a2", "head": "the bus stop on Claxby Street", "en": "the", "vi": "Tên phố đã xác định trạm nào."},
    {"key": "a3", "head": "a bike", "en": "a", "vi": "Một chiếc bất kỳ, cô chưa có."},
    {"key": "a4", "head": "parking · storage · pollution", "en": "uncountable", "vi": "Không có mạo từ không xác định, không thêm -s."},
    {"key": "a5", "head": "in the evening · the dentist", "en": "the", "vi": "Cụm cố định: buổi trong ngày, đi khám nha sĩ."},
]
TENSES = [
    {"key": "t1", "head": "lived there when I was a kid", "en": "past simple", "vi": "Thời gian đã qua, đã kết thúc."},
    {"key": "t2", "head": "stopped driving ages ago", "en": "past simple + ago", "vi": "Cách đây bao lâu: luôn là quá khứ đơn."},
    {"key": "t3", "head": "any time I've been in town", "en": "present perfect", "vi": "Trải nghiệm tính đến bây giờ."},
    {"key": "t4", "head": "would like · we'd have to", "en": "would", "vi": "Điều chưa có thật: cô chưa có xe đạp."},
]

POST = [
    {"kind": "title", "hook": "Bạn chọn đúng, nhưng chữ nào của bài nghe khớp với chữ của ghi chú?", "lines": [
        {"say": "Bạn chọn đúng, nhưng bạn có chỉ ra được chữ nào của bài nghe khớp với chữ của ghi chú không?", "show": "hook"},
        {"say": "Buổi này ta đối chiếu từng ghi chú với đúng câu trong bài nghe, đọc to câu đúng. Rồi ta xem lại mạo từ và thì trong lời thoại."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu 1 đến 4", "title": "Thông tin, lý do của chuyến đi",
     "data": {"cols": ["Câu", "Bài nghe", "Ghi chú → đáp án"], "rows": KEY_1, "rule": "Ghi chú nói lại bằng chữ khác: purpose nghe ra reason, gave up nghe ra stopped."}, "lines": [
        {"say": "Câu một: ghi chú không nói mã bưu chính mà nói mã của địa chỉ nhà. Chép đúng từng chữ, từng số.", "show": "k1"},
        {"say": "Câu hai: người phỏng vấn nói ngày hai mươi tư. Cô đoán là ngày hai mươi lăm, rồi tự sửa lại là anh nói đúng. Đáp án là ngày được xác nhận.", "show": "k2"},
        {"say": "Câu ba: ghi chú viết mục đích chính, bài nghe nói lý do chính. Mua sắm chỉ là việc phụ.", "show": "k3"},
        {"en": "I did some shopping but the main reason I came here was to go to the dentist."},
        {"say": "Câu bốn: ghi chú viết bỏ lái xe, bài nghe nói thôi lái xe, vì khó tìm chỗ đỗ.", "show": "k4"},
        {"say": "Ghi chú nói lại bằng chữ khác: mục đích thành lý do chính, bỏ thành thôi.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu 5 đến 7", "title": "Chuyến xe buýt hôm nay",
     "data": {"cols": ["Câu", "Bài nghe", "Ghi chú → đáp án"], "rows": KEY_2, "rule": "Tên được đánh vần thì ghép đúng chữ cái; lời phàn nàn nằm sau but; mạo từ đã in sẵn thì không viết lại."}, "lines": [
        {"say": "Câu năm: người phỏng vấn đánh vần tên phố. Bạn ghép từng chữ cái, viết hoa chữ đầu.", "show": "j1"},
        {"say": "Câu sáu: cô khen xe tiện, nhanh khi đúng giờ, rồi phàn nàn sau chữ but: sáng nay xe đến trễ.", "show": "j2"},
        {"say": "Câu bảy: cô phải chờ xe rất lâu vào buổi tối. Ghi chú đã in sẵn the, nên chỉ điền một từ.", "show": "j3"},
        {"en": "I've noticed you have to wait a long time for a bus."},
        {"say": "Tên được đánh vần thì ghép đúng chữ cái. Lời phàn nàn nằm sau but. Mạo từ đã in sẵn thì không viết lại.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu 8 đến 10", "title": "Ô tô và xe đạp",
     "data": {"cols": ["Câu", "Bài nghe", "Ghi chú → đáp án"], "rows": KEY_3, "rule": "Nghe đúng người: chồng cô lái xe đi chơi golf, còn cô dùng xe để đi siêu thị."}, "lines": [
        {"say": "Câu tám: ghi chú viết phần lớn, bài nghe nói chủ yếu. Cô dùng ô tô chủ yếu để đi siêu thị. Câu lạc bộ golf là chỗ chồng cô lái xe tới vào cuối tuần.", "show": "n1"},
        {"say": "Câu chín: ghi chú viết tránh, bài nghe nói không thích lắm, vì ô nhiễm. Chỗ đỗ xe là lý do cô thôi lái ô tô, không phải lý do này.", "show": "n2"},
        {"say": "Câu mười: căn hộ của cô không có chỗ cất đồ. Hành lang là nơi cô sẽ phải để xe, không phải thứ căn hộ thiếu.", "show": "n3"},
        {"say": "Nghe đúng người: chồng cô lái xe đi chơi golf, còn cô dùng xe để đi siêu thị.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Mạo từ trong lời thoại", "title": "Vì sao có the, có a, hoặc không có mạo từ",
     "data": {"cols": ["Trong bài", "Mạo từ", "Vì sao"], "rows": ARTICLES, "rule": "Không đếm được thì không a, không -s; đã xác định thì the; một cái chưa có thì a; by + phương tiện thì không mạo từ."}, "lines": [
        {"say": "Giờ xem lại mạo từ trong lời thoại. Cô đi bằng xe buýt: sau by, phương tiện không có mạo từ.", "show": "a1"},
        {"say": "Cô lên xe ở trạm trên phố Claxby. Tên phố đã xác định trạm nào, nên có the.", "show": "a2"},
        {"say": "Cô muốn mua một chiếc xe đạp. Cô chưa có, một chiếc bất kỳ, nên dùng mạo từ không xác định.", "show": "a3"},
        {"en": "But I would like to get a bike."},
        {"say": "Chỗ đỗ xe, chỗ cất đồ, sự ô nhiễm: cả ba đều không đếm được. Không có mạo từ không xác định, không thêm đuôi số nhiều. Đó cũng là ba đáp án của bài.", "show": "a4"},
        {"say": "Buổi tối và đi khám nha sĩ là hai cụm cố định, luôn có the.", "show": "a5"},
        {"say": "Tóm lại: không đếm được thì không có đuôi số nhiều; đã xác định thì dùng the; một cái chưa có thì dùng mạo từ không xác định; sau by thì không có mạo từ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Thì trong lời thoại", "title": "Bốn tuần, bốn cách nói về thời gian",
     "data": {"cols": ["Trong bài", "Thì", "Vì sao"], "rows": TENSES, "rule": "Chọn thì theo ý người nói: đã kết thúc, cách đây bao lâu, trải nghiệm đến bây giờ, hay chưa có thật."}, "lines": [
        {"say": "Lời thoại này dùng thì của cả bốn tuần. Người phỏng vấn kể bà mình từng sống ở đó hồi anh còn nhỏ: thời gian đã qua, dùng quá khứ đơn.", "show": "t1"},
        {"en": "My grandmother lived there when I was a kid."},
        {"say": "Cô thôi lái xe từ lâu. Có chữ ago thì luôn dùng quá khứ đơn.", "show": "t2"},
        {"say": "Mỗi lần cô ở trong thành phố buổi tối, tính đến bây giờ: hiện tại hoàn thành chỉ trải nghiệm.", "show": "t3"},
        {"say": "Cô muốn có xe đạp, nhưng chưa có. Việc để xe ngoài hành lang là điều chưa có thật, nên cô dùng would. Tuần sau ta học kỹ cách nói này.", "show": "t4"},
        {"en": "So we'd have to leave it in the hall outside the flat."},
        {"say": "Chọn thì theo ý người nói: đã kết thúc, cách đây bao lâu, trải nghiệm đến bây giờ, hay chưa có thật.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: mười lăm câu chọn về mạo từ và thì trong bài nghe, rồi viết vài câu về cách bạn đi lại.", "lines": [
        {"say": "Hết phần giảng. Bạn làm mười lăm câu chọn về mạo từ và thì trong bài nghe. Rồi viết vài câu về cách bạn đi lại trong thành phố.", "show": "title"},
    ]},
]

S_WORDS = [["dentist", "check-up", "comment", "floor", "hall", "keen"]]
TITLES = ["Từ để nghe lại · khám răng, góp ý, căn hộ"]
LECTURES = [SITTING_1]
LISTEN_TITLES = ["Nghe chủ động · chuẩn bị rồi nghe lại bài", "Nghe lại · đối chiếu đáp án, mạo từ và thì"]


def reshape(sessions: list[dict]) -> list[dict]:
    """The vocabulary sitting gets its lecture and title; every other sitting is kept as built."""
    for i, lecture in enumerate(LECTURES):
        ses = sessions[i]
        words = [s["headword"] for s in lecture if s.get("kind") == "word"]
        assert words == S_WORDS[i], (i, words)
        assert sorted(words) == sorted(ses["vocab"]), (i, set(words) ^ set(ses["vocab"]))
        ses["lecture"] = lecture
        ses["title_vi"] = TITLES[i]
    return sessions


def finish(sessions: list[dict], bank: dict[str, list[dict]]) -> list[dict]:
    """The order of the day: the words, prepare and listen (lecture + the recording), type the answers, go over the
    answers with the articles and tenses of the recording (lecture + the choice items), then the learner's own sentences."""
    mine = next(s for s in sessions if s["title_vi"].startswith("Vận dụng"))
    listen = next(s for s in sessions if s["title_vi"].startswith("Nghe kỹ"))
    receive = [s for s in sessions if s["title_vi"].startswith("Tiếp nhận")]
    typed = [s for s in sessions if s["title_vi"].startswith("Rèn luyện")]
    assert len(receive) == 1 and len(typed) == 1, (receive, typed)
    pre = {"title_vi": LISTEN_TITLES[0], "lecture": PRE, "check": list(listen["check"]),
           "can_do_vi": "Sau buổi này bạn biết đoán cách bài nghe nói lại chữ của ghi chú, giữ đúng giới hạn một từ khi mạo từ đã in sẵn, nhận ra ba bẫy của bài, rồi làm 10 câu của bài nghe.",
           "use_vi": "Nghe lại một bài quen với câu hỏi mới cho thấy bạn hiểu lời thoại hay chỉ nhớ đáp án."}
    post = {"title_vi": LISTEN_TITLES[1], "lecture": POST, "check": list(receive[0]["check"]),
            "can_do_vi": "Sau buổi này bạn giải thích được mỗi đáp án bằng đúng câu trong bài nghe, giải thích mạo từ và danh từ đếm được trong lời thoại, rồi chọn đúng thì theo ý người nói.",
            "use_vi": "Part 1 chấm từng chữ: hiểu vì sao có hay không có mạo từ giúp bạn không mất điểm oan."}
    vocab = [s for s in sessions if s.get("lecture") in LECTURES]
    rest = [s for s in sessions if s not in (mine, listen, *receive, *typed, *vocab)]
    assert not rest, [s["title_vi"] for s in rest]
    sessions[:] = [*vocab, pre, typed[0], post, mine]
    for s in sessions:
        assert len(s["title_vi"]) <= 70, s["title_vi"]
    return sessions
