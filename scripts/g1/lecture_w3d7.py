"""Week 3 · Day 7 (build day 37): careful listening, "Working at Milo's Restaurants" (Part 1, notes). Four lectures written
by hand (lesson_audio.build_authored_lecture): one before listening (the situation, reading the notes first and guessing the
kind of word, the traps of a refusal / an old and a new figure / a limit that follows, copying the exact word), two short
vocabulary sittings with the words to hear first, and one after listening (going over only the right answers, the paraphrase
between note and recording, why each trap is wrong). vocab_day() gives the two vocabulary sittings their lecture (reshape);
finish() builds the order of the day.

Sources: the course's listening work (Week 1 syllabus: read the questions first and guess how they may be said; the answer
table "paraphrase, traps"; session 3: only the right answer is read out, so a wrong one does not stay in the memory) and
session 6's rule for filling a gap (copy the exact word of the text, plural included; read the words round the gap to know
what kind of word fits; the spelling and the limit of words of the task). The examples of the first lecture are invented and
are not the notes of the recording, so that no answer is given away.
No teacher, book or page is named on the slides or in the narration.

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-04.
"""

PRON = {
    "provide": "/prəˈvaɪd/",
    "vacancy": "/ˈveɪkənsi/",
    "reputation": "/ˌrepjuˈteɪʃn/",
    "requirement": "/rɪˈkwaɪəmənt/",
    "reference": "/ˈrefrəns/",
    "employee": "/ɪmˈplɔɪiː/",
    "demanding": "/dɪˈmɑːndɪŋ/",
    "supervisor": "/ˈsuːpəvaɪzə(r)/",
    "responsibility": "/rɪˌspɒnsəˈbɪləti/",
    "portion": "/ˈpɔːʃn/",
    "procedure": "/prəˈsiːdʒə(r)/",
    "stock": "/stɒk/",
    "delivery": "/dɪˈlɪvəri/",
    "straightforward": "/ˌstreɪtˈfɔːwəd/",
}

NOTES = {
    "provide": "Cấu trúc hay gặp: provide something for someone. Danh từ của nó là provision; ghi chú của đề dùng dạng bị động: provided.",
    "vacancy": "Danh từ đếm được: a vacancy, some vacancies. Cũng dùng cho phòng trống ở khách sạn.",
    "reputation": "Tiếng tốt hoặc tiếng xấu đều gọi là reputation: a good reputation, a bad reputation.",
    "requirement": "require là đòi hỏi; requirement là điều được đòi hỏi. Hay đi với meet the requirements.",
    "reference": "Ở đây là thư hoặc người giới thiệu cho một người xin việc: provide references.",
    "employee": "employ là thuê người làm; đuôi -ee chỉ người nhận hành động: người được thuê. Người thuê là employer.",
    "demanding": "Tính từ: đòi hỏi nhiều công sức và sự chú ý. A demanding job, a demanding boss.",
    "supervisor": "supervise là giám sát; đuôi -or chỉ người làm việc đó. Trong bếp nhà hàng, supervisor trông coi cả ca.",
    "responsibility": "responsible là chịu trách nhiệm; responsibility là trách nhiệm. Cụm: be responsible for.",
    "portion": "Một phần hoặc một suất của món ăn: a large portion of fries.",
    "procedure": "Cách làm theo từng bước đã quy định. Phát âm Anh: /prəˈsiːdʒə/.",
    "stock": "Hàng hóa đang có sẵn. Cụm: in stock (còn hàng), out of stock (hết hàng), check the stock.",
    "delivery": "deliver là giao; delivery là việc giao hoặc lô hàng được giao, đếm được: deliveries.",
    "straightforward": "Không rắc rối, dễ làm theo. Trong bài nghe, người nói dùng nó để nói việc nghe có vẻ đơn giản.",
}

# ============================================================ lecture 1: before listening

SITUATION = [
    {"key": "p1", "icon": "discuss", "label": "Cuộc trò chuyện", "kind": "bg", "en": "A recruiter talks to someone who wants a job.", "vi": "Nhân viên tuyển dụng nói chuyện với người xin việc."},
    {"key": "p2", "icon": "star", "label": "Phúc lợi", "kind": "event", "en": "First, what the company offers its staff.", "vi": "Công ty cho nhân viên những gì."},
    {"key": "p3", "icon": "checklist", "label": "Yêu cầu", "kind": "chain", "en": "Then, what kind of person it wants.", "vi": "Công ty tìm kiểu người thế nào."},
    {"key": "p4", "icon": "roadmap", "label": "Vị trí", "kind": "chain", "en": "Last, two jobs that are open now.", "vi": "Hai việc đang tuyển."},
]
GUESS = [
    {"key": "r1", "head": "Free ( ) for every guest", "en": "a noun", "vi": "Sau chữ free thường là một danh từ."},
    {"key": "r2", "head": "Pay: £ ( ) a week", "en": "a number", "vi": "Có dấu £ và chữ a week: điền một con số."},
    {"key": "r3", "head": "Lives on ( ) Road", "en": "a name · spelled out", "vi": "Tên riêng: người nói sẽ đánh vần từng chữ cái."},
    {"key": "r4", "head": "The ( ) opens at nine", "en": "a singular noun", "vi": "Động từ opens có đuôi s: chủ ngữ là số ít."},
]
TRAPS = [
    {"key": "x1", "wrong": "Free parking", "right": "A bike shed instead", "why": "Người nghe hỏi một điều, người tuyển dụng trả lời là không. Chỉ điều được xác nhận mới vào ghi chú."},
    {"key": "x2", "wrong": "£7.00", "right": "£7.25", "why": "Cùng một đoạn có ba con số: lương cũ, lương lúc đầu, lương sau thử việc. Ghi chú hỏi đúng một con số."},
    {"key": "x3", "wrong": "Open at weekends", "right": "Open on Saturday only", "why": "Câu sau thường giới hạn câu trước. Nghe hết lượt thoại rồi mới chốt."},
]
COPY = [
    {"key": "c1", "head": "Giữ nguyên số nhiều", "en": "shifts · not shift", "vi": "Nghe thấy dạng số nhiều thì viết dạng số nhiều."},
    {"key": "c2", "head": "Đúng chính tả", "en": "Hartley · H-A-R-T-L-E-Y", "vi": "Tên được đánh vần: ghép từng chữ cái, viết hoa chữ đầu."},
    {"key": "c3", "head": "Đúng giới hạn từ", "en": "ONE WORD AND/OR A NUMBER", "vi": "Hai từ là sai dù đúng ý."},
    {"key": "c4", "head": "Con số", "en": "£7.25 · 7.25", "vi": "Chép đúng con số nghe được; dấu £ đã in sẵn nên không cần gõ lại."},
]

PRE = [
    {"kind": "title", "hook": "Bạn đang xin việc ở một nhà hàng: người tuyển dụng sẽ nói gì với bạn?", "lines": [
        {"say": "Bạn đang xin việc ở một nhà hàng. Người tuyển dụng sẽ nói gì với bạn? Bạn phải ghi lại những gì?", "show": "hook"},
        {"say": "Bài nghe hôm nay là một cuộc trò chuyện như vậy. Bạn điền vào ghi chú khi nghe. Bạn đã có từ để nghe; giờ ta chuẩn bị thêm ba việc."},
    ]},
    {"kind": "scene", "visual": "story_strip", "eyebrow": "Tình huống", "title": "Một cuộc trò chuyện về việc làm",
     "data": {"frame": "strip", "panels": SITUATION, "rule": "Biết trước cuộc trò chuyện đi theo thứ tự nào thì tai chỉ còn phải bắt từ cần điền."}, "lines": [
        {"say": "Một nhân viên tuyển dụng nói chuyện với một người đang tìm việc ở nhà hàng.", "show": "p1"},
        {"say": "Đầu tiên, chị nói về phúc lợi: công ty cho nhân viên những gì.", "show": "p2"},
        {"say": "Tiếp theo là yêu cầu: công ty muốn tìm kiểu người thế nào.", "show": "p3"},
        {"say": "Cuối cùng là hai vị trí đang tuyển. Mỗi phần ứng với một nhóm câu hỏi trong ghi chú, theo đúng thứ tự.", "show": "p4"},
        {"say": "Ghi chú đi cùng thứ tự với bài nghe, nên biết bài đang ở phần nào là biết sắp phải nghe gì.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Việc thứ nhất", "title": "Đọc ghi chú trước, đoán loại từ",
     "data": {"cols": ["Ghi chú", "Cần điền", "Dấu hiệu"], "rows": GUESS,
              "rule": "Đoán loại từ trước khi nghe: tai tìm đúng một loại từ thay vì tìm mọi thứ."}, "lines": [
        {"say": "Trước khi bài nghe bắt đầu, bạn có mấy chục giây đọc ghi chú. Đừng bỏ phí: nhìn chữ quanh chỗ trống và đoán xem cần điền loại từ nào. Ghi chú đầu tiên như thế này.", "show": "r1"},
        {"en": "Free ... for every guest."},
        {"say": "Sau chữ free thường là một danh từ, nên tai chỉ tìm một danh từ.", "show": "r1"},
        {"say": "Ghi chú thứ hai có dấu bảng Anh và chữ một tuần. Chỗ trống là một con số.", "show": "r2"},
        {"say": "Ghi chú thứ ba nằm trước chữ đường. Đó là một tên riêng. Người nói thường đánh vần tên riêng.", "show": "r3"},
        {"say": "Ghi chú thứ tư có động từ opens ngay sau chỗ trống. Động từ chia theo chủ ngữ số ít, nên từ cần điền là danh từ số ít.", "show": "r4"},
        {"say": "Đoán loại từ trước khi nghe. Tai tìm đúng một loại từ sẽ nhanh hơn nhiều so với tai tìm mọi thứ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "fix_pairs", "eyebrow": "Việc thứ hai", "title": "Ba bẫy của phần điền ghi chú",
     "data": {"rows": TRAPS, "rule": "Nghe hết lượt thoại rồi mới chốt: điều được xác nhận thường nằm ở câu cuối."}, "lines": [
        {"say": "Bẫy thứ nhất: người nghe hỏi một điều. Câu trả lời là không.", "show": "x1"},
        {"en": "Is there free parking? Um, I don't think so."},
        {"say": "Nếu bạn ghi theo chữ vừa nghe thấy, bạn sẽ ghi sai. Chỉ điều được xác nhận mới vào ghi chú.", "show": "x1"},
        {"say": "Bẫy thứ hai: cùng một đoạn nói ba con số, lương cũ, lương lúc đầu và lương sau thử việc. Ghi chú hỏi đúng một con số trong ba.", "show": "x2"},
        {"en": "I used to earn seven pounds. You would start on seven twenty-five."},
        {"say": "Bẫy thứ ba: người nói nêu điều đúng, rồi giới hạn lại ở câu sau.", "show": "x3"},
        {"en": "Is the gym open at weekends? Only on Saturday."},
        {"say": "Nghe hết lượt thoại rồi mới chốt, vì điều được xác nhận thường nằm ở câu cuối.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Việc thứ ba", "title": "Chép đúng từ trong bài",
     "data": {"cols": ["Quy tắc", "Ví dụ", "Nghĩa là"], "rows": COPY,
              "rule": "Đáp án là từ của bài nghe, chép đúng chữ, đúng chính tả, đúng số lượng từ."}, "lines": [
        {"say": "Việc thứ ba là chép. Điểm nằm ở chữ bạn viết ra, nên có bốn quy tắc. Thứ nhất: nghe thấy dạng số nhiều thì viết dạng số nhiều.", "show": "c1"},
        {"say": "Thứ hai: khi người nói đánh vần một cái tên, ghép từng chữ cái và viết hoa chữ đầu.", "show": "c2"},
        {"en": "Hartley. H-A-R-T-L-E-Y."},
        {"say": "Thứ ba: đề cho một từ thì chỉ viết một từ. Hai từ là sai, dù đúng ý.", "show": "c3"},
        {"say": "Thứ tư: gặp con số thì chép đúng con số nghe được. Dấu bảng Anh đã in sẵn trong ghi chú, nên không cần gõ lại.", "show": "c4"},
        {"say": "Tóm lại, đáp án là chữ của bài nghe: đúng chữ, đúng chính tả, đúng số lượng từ.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: nghe bài Working at Milo's Restaurants và chọn đáp án.", "lines": [
        {"say": "Hết phần chuẩn bị. Bây giờ bạn nghe bài: đọc câu hỏi trước, nghe lại bao nhiêu lần cũng được, rồi mới xem lời giải.", "show": "title"},
    ]},
]

# ============================================================ the two vocabulary sittings

FAMILY = [
    {"key": "f1", "head": "supervise", "en": "supervisor", "vi": "giám sát → người giám sát"},
    {"key": "f2", "head": "require", "en": "requirement", "vi": "đòi hỏi → điều được đòi hỏi"},
    {"key": "f3", "head": "deliver", "en": "delivery", "vi": "giao hàng → việc giao hàng"},
    {"key": "f4", "head": "responsible", "en": "responsibility", "vi": "chịu trách nhiệm → trách nhiệm"},
]

SITTING_1 = [
    {"kind": "title", "hook": "Ngoài tiền lương, bạn mong công ty cho bạn những gì?", "lines": [
        {"say": "Đi làm ở một nhà hàng lớn, ngoài tiền lương, bạn mong công ty cho bạn những gì?", "show": "hook"},
        {"say": "Bảy từ của buổi này là bảy từ bạn sẽ gặp ở nửa đầu bài nghe. Đó là công ty tốt ở điểm nào, cùng kiểu người họ tìm."},
    ]},
    {"kind": "word", "headword": "provide", "lines": [
        {"say": "Cung cấp. Bạn sẽ nghe và đọc nó ngay trong ghi chú, ở dạng bị động: được cung cấp cho mọi nhân viên."},
        {"en": "The company provides training for all staff.", "vi": "Công ty cung cấp chương trình đào tạo cho mọi nhân viên.", "gap": True},
    ]},
    {"kind": "word", "headword": "vacancy", "lines": [
        {"say": "Một vị trí đang tuyển, một chỗ còn trống. Người tuyển dụng nói về các vị trí đang tuyển ở công ty."},
    ]},
    {"kind": "word", "headword": "reputation", "lines": [
        {"say": "Danh tiếng. Tiếng tốt hay tiếng xấu đều gọi là reputation, nên phải nghe tính từ đi kèm."},
        {"en": "The hotel has a good reputation.", "vi": "Khách sạn có tiếng tốt.", "gap": True},
    ]},
    {"kind": "word", "headword": "requirement", "lines": [
        {"say": "Require là đòi hỏi; requirement là điều được đòi hỏi, điều kiện bắt buộc. Phần giữa bài nói về những yêu cầu của công ty."},
    ]},
    {"kind": "word", "headword": "reference", "lines": [
        {"say": "Thư giới thiệu, hoặc người giới thiệu cho một người xin việc. Người xin việc nói anh có thể cung cấp thư giới thiệu."},
        {"en": "My last manager wrote me a reference.", "vi": "Quản lý cũ của tôi đã viết cho tôi một thư giới thiệu.", "gap": True},
    ]},
    {"kind": "word", "headword": "employee", "lines": [
        {"say": "Employ là thuê người làm; đuôi ee chỉ người nhận hành động, nên employee là người được thuê, tức nhân viên. Người thuê là employer."},
    ]},
    {"kind": "word", "headword": "demanding", "lines": [
        {"say": "Đòi hỏi cao, khắt khe. Một công việc demanding cần nhiều công sức và sự chú ý. Người xin việc dùng chữ này để tả nơi anh làm trước đây."},
        {"en": "She has a demanding job.", "vi": "Cô ấy có một công việc đòi hỏi rất cao.", "gap": True},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: bảy từ về các vị trí tuyển dụng.", "lines": [
        {"say": "Hết buổi từ thứ nhất. Buổi sau là bảy từ của nửa sau bài nghe: hai vị trí đang tuyển và việc phải làm ở mỗi vị trí.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "Ai kiểm tra suất ăn trong bếp mỗi sáng?", "lines": [
        {"say": "Trong bếp của một nhà hàng lớn, ai kiểm tra các suất ăn và việc vệ sinh mỗi sáng?", "show": "hook"},
        {"say": "Câu trả lời nằm trong bài nghe. Trước đó là bảy từ về các vị trí đang tuyển, trong bài nghe và trong ghi chú."},
    ]},
    {"kind": "word", "headword": "supervisor", "lines": [
        {"say": "Supervise là giám sát; đuôi or chỉ người làm việc đó: người giám sát. Vị trí đầu tiên trong bài là giám sát ca sáng."},
        {"en": "The supervisor checks the work every morning.", "vi": "Người giám sát kiểm tra công việc mỗi sáng.", "gap": True},
    ]},
    {"kind": "word", "headword": "responsibility", "lines": [
        {"say": "Trách nhiệm, nhiệm vụ. Từ này dài, có năm âm tiết. Trọng âm rơi vào âm tiết thứ tư. Nghe kỹ trọng âm để nhận ra nó khi nói nhanh."},
    ]},
    {"kind": "word", "headword": "portion", "lines": [
        {"say": "Một phần, một suất ăn. Trong bếp, người ta kiểm tra mỗi suất có đúng lượng quy định không."},
    ]},
    {"kind": "word", "headword": "procedure", "lines": [
        {"say": "Quy trình: cách làm theo từng bước đã được quy định. Để ý cách đọc kiểu Anh: âm cuối là đờ-dờ, không phải chờ."},
        {"en": "Follow the safety procedure at all times.", "vi": "Luôn làm theo quy trình an toàn.", "gap": True},
    ]},
    {"kind": "word", "headword": "stock", "lines": [
        {"say": "Hàng hóa đang có sẵn trong kho. Cụm in stock nghĩa là còn hàng."},
    ]},
    {"kind": "word", "headword": "delivery", "lines": [
        {"say": "Deliver là giao; delivery là việc giao hàng, hoặc một lô hàng được giao. Từ này đếm được, nên số nhiều là deliveries. Hãy nhớ dạng này, vì đáp án có thể cần số nhiều."},
        {"en": "The delivery arrives before breakfast.", "vi": "Hàng được giao đến trước bữa sáng.", "gap": True},
    ]},
    {"kind": "word", "headword": "straightforward", "lines": [
        {"say": "Đơn giản, dễ làm theo, không rắc rối. Người xin việc dùng chữ này để nói việc ấy nghe cũng đơn giản."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Một họ từ", "title": "Biết từ gốc, nghe ra danh từ",
     "data": {"cols": ["Từ gốc", "Danh từ", "Nghĩa"], "rows": FAMILY, "rule": "Nghe được từ gốc trong một danh từ dài là hiểu được nó, dù chưa gặp bao giờ."}, "lines": [
        {"say": "Bốn danh từ dài của hai buổi này đều sinh ra từ một từ gốc ngắn. Supervise là giám sát, thành người giám sát.", "show": "f1"},
        {"say": "Require là đòi hỏi, thành điều được đòi hỏi.", "show": "f2"},
        {"say": "Deliver là giao hàng, thành việc giao hàng.", "show": "f3"},
        {"say": "Responsible là chịu trách nhiệm, thành trách nhiệm.", "show": "f4"},
        {"say": "Khi nghe, danh từ dài trôi qua rất nhanh. Bắt được từ gốc ở giữa là hiểu được nó, dù bạn chưa gặp bao giờ.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: chuẩn bị trước khi nghe, rồi nghe bài.", "lines": [
        {"say": "Hết buổi từ thứ hai. Buổi sau là ba việc cần chuẩn bị trước khi nghe, rồi bạn nghe bài.", "show": "title"},
    ]},
]

# ============================================================ lecture 2: after listening

KEY_1 = [
    {"key": "k1", "head": "1", "en": "all employees get training", "vi": "= provided for all staff → training"},
    {"key": "k2", "head": "2", "en": "a discount at any of their restaurants", "vi": "chỉ ngày thường: cuối tuần chị đáp không → discount"},
    {"key": "k3", "head": "3", "en": "the company will pay for you to get a taxi home", "vi": "= provided after midnight → taxi"},
]
KEY_2 = [
    {"key": "j1", "head": "4", "en": "a really high level of service", "vi": "= high standard of → service"},
    {"key": "j2", "head": "5", "en": "a certificate in English", "vi": "= qualification in → English"},
    {"key": "j3", "head": "6", "en": "W-I-V-E-N-H-O-E", "vi": "tên được đánh vần → Wivenhoe"},
    {"key": "j4", "head": "7", "en": "cleaning the equipment", "vi": "thứ phải sạch → equipment"},
]
KEY_3 = [
    {"key": "n1", "head": "8", "en": "to begin with, you'd be getting £9.75", "vi": "lúc đầu → 9.75"},
    {"key": "n2", "head": "9", "en": "sorting out all the deliveries", "vi": "= organising → deliveries (số nhiều)"},
    {"key": "n3", "head": "10", "en": "you do get one Sunday off every four weeks", "vi": "= once a month → Sunday"},
]
WHY_WRONG = [
    {"key": "w1", "wrong": "Câu 1: uniforms", "right": "I guess not ...", "why": "Người xin việc hỏi về đồng phục, và chị đáp là không. Điều bị từ chối không phải là điều công ty cung cấp."},
    {"key": "w2", "wrong": "Câu 3: bike", "right": "I think I'd use my bike.", "why": "Đó là kế hoạch của người xin việc, không phải điều công ty trả tiền."},
    {"key": "w3", "wrong": "Câu 8: 9.50 hoặc 11.25", "right": "to begin with, £9.75", "why": "9.50 là lương việc cũ; 11.25 là mức sau ba tháng. Ghi chú hỏi lương lúc bắt đầu."},
    {"key": "w4", "wrong": "Câu 10: Monday", "right": "closed on Mondays", "why": "Thứ Hai là ngày nhà hàng đóng cửa mỗi tuần. Ngày nghỉ một lần trong bốn tuần là Chủ nhật."},
]

POST = [
    {"kind": "title", "hook": "Bạn chọn đúng, nhưng có chỉ ra được câu nào trong bài cho đáp án đó không?", "lines": [
        {"say": "Bạn chọn đúng, nhưng bạn có chỉ ra được câu nào trong bài nghe cho đáp án đó không? Làm đúng mà không biết vì sao thì lần sau vẫn có thể sai.", "show": "hook"},
        {"say": "Buổi này ta đối chiếu từng ghi chú với đúng câu trong bài nghe. Mỗi câu ta đọc to câu đúng; lựa chọn dễ nhầm chỉ nhắc ngắn bằng tiếng Việt để thấy nó lệch ở đâu, để đầu óc không bị nhiễu."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu 1 đến 3", "title": "Phúc lợi của công ty",
     "data": {"cols": ["Câu", "Bài nghe", "Đáp án"], "rows": KEY_1, "rule": "Đáp án là cách nói khác của câu trong bài nghe: provided là cách nói khác của get hoặc pay for."}, "lines": [
        {"say": "Câu một hỏi công ty cung cấp gì cho mọi nhân viên. Chị nói mọi nhân viên đều được đào tạo, kể cả nhân viên tạm thời.", "show": "k1"},
        {"en": "All employees get training."},
        {"say": "Câu hai: chị nói nhân viên được giảm giá ở mọi nhà hàng của công ty. Người xin việc hỏi về cuối tuần và chị đáp là không, nên chỉ giảm giá vào ngày thường.", "show": "k2"},
        {"say": "Câu ba: sau nửa đêm, công ty trả tiền để nhân viên đi taxi về nhà.", "show": "k3"},
        {"en": "The company will pay for you to get a taxi home."},
        {"say": "Đáp án là cách nói khác của câu trong bài nghe. Ghi chú nói được cung cấp, còn bài nghe nói công ty trả tiền hoặc nhân viên nhận được.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu 4 đến 7", "title": "Yêu cầu và vị trí đầu tiên",
     "data": {"cols": ["Câu", "Bài nghe", "Đáp án"], "rows": KEY_2, "rule": "Từ khóa của ghi chú và từ khóa của bài nghe hiếm khi giống nhau: standard nghe ra level, qualification nghe ra certificate."}, "lines": [
        {"say": "Câu bốn: người xin việc kể nơi làm trước phải phục vụ ở mức rất cao. Chị đáp điều đó cũng quan trọng ở công ty này. Tiêu chuẩn cao là về dịch vụ.", "show": "j1"},
        {"say": "Câu năm: chị nói anh cần có chứng chỉ tiếng Anh. Qualification trong ghi chú là certificate trong bài nghe. Viết hoa chữ đầu như tên một ngôn ngữ.", "show": "j2"},
        {"say": "Câu sáu: chị đánh vần tên phố. Bạn ghép từng chữ cái lại.", "show": "j3"},
        {"en": "Wivenhoe. W-I-V-E-N-H-O-E."},
        {"say": "Câu bảy: động từ is theo sau chỗ trống, nên cần một danh từ số ít. Thứ phải được làm sạch là thiết bị.", "show": "j4"},
        {"say": "Từ khóa của ghi chú và của bài nghe hiếm khi giống nhau: tiêu chuẩn nghe ra mức độ, bằng cấp nghe ra chứng chỉ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Câu 8 đến 10", "title": "Lương, giao hàng, ngày nghỉ",
     "data": {"cols": ["Câu", "Bài nghe", "Đáp án"], "rows": KEY_3, "rule": "Ba câu cuối đều có bẫy: nhiều con số, số nhiều, và hai ngày gần nhau. Nghe hết lượt thoại rồi mới chốt."}, "lines": [
        {"say": "Câu tám: ba con số được nói, lương cũ, lương lúc đầu và lương sau ba tháng. Ghi chú hỏi lương khởi điểm, nên chọn con số đi sau cụm lúc đầu. Đó là chín phẩy bảy mươi lăm bảng.", "show": "n1"},
        {"en": "To begin with, you'd be getting nine pounds seventy-five."},
        {"say": "Câu chín: người nói liệt kê việc phải làm với hàng hóa và việc giao hàng. Chép đúng số nhiều, vì người nói dùng số nhiều.", "show": "n2"},
        {"say": "Câu mười: nhà hàng đóng cửa vào thứ Hai mỗi tuần, nhưng nhân viên được nghỉ một ngày Chủ nhật sau mỗi bốn tuần. Một lần mỗi tháng là cách nói lại của sau mỗi bốn tuần.", "show": "n3"},
        {"say": "Ba câu cuối đều có bẫy: nhiều con số, số nhiều và hai ngày gần nhau. Nghe hết lượt thoại rồi mới chốt.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "fix_pairs", "eyebrow": "Vì sao sai", "title": "Bốn lựa chọn dễ nhầm",
     "data": {"rows": WHY_WRONG, "rule": "Nghe được chữ quen chưa đủ: phải khớp cả ý, cả người làm, cả mốc thời gian."}, "lines": [
        {"say": "Lựa chọn dễ nhầm thứ nhất: đồng phục. Người xin việc hỏi. Chị đáp là không. Điều bị từ chối không phải điều công ty cung cấp.", "show": "w1"},
        {"say": "Thứ hai: xe đạp. Đó là kế hoạch của người xin việc, không phải điều công ty trả tiền.", "show": "w2"},
        {"say": "Thứ ba: hai con số khác của câu tám. Một là lương việc cũ, một là mức sau ba tháng.", "show": "w3"},
        {"say": "Thứ tư: thứ Hai. Đó là ngày nhà hàng đóng cửa mỗi tuần, không phải ngày nghỉ mỗi tháng một lần.", "show": "w4"},
        {"say": "Nghe được chữ quen chưa đủ. Đáp án đúng phải khớp cả ý, cả người làm và cả mốc thời gian.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: gõ lại đáp án như đề thật, rồi viết vài câu về công việc đầu tiên bạn muốn có.", "lines": [
        {"say": "Hết phần giảng. Bạn gõ lại mười đáp án như trong đề thật: chép đúng từ, đúng chính tả, giữ nguyên số nhiều. Rồi viết vài câu về công việc đầu tiên bạn muốn có.", "show": "title"},
    ]},
]

S_WORDS = [
    ["provide", "vacancy", "reputation", "requirement", "reference", "employee", "demanding"],
    ["supervisor", "responsibility", "portion", "procedure", "stock", "delivery", "straightforward"],
]
TITLES = ["Từ để nghe trước · phúc lợi và yêu cầu", "Từ để nghe trước · các vị trí tuyển dụng"]
LECTURES = [SITTING_1, SITTING_2]
LISTEN_TITLES = ["Nghe chủ động · chuẩn bị rồi nghe bài", "Nghe lại · đối chiếu đáp án và cách nói lại"]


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


def finish(sessions: list[dict], bank: dict[str, list[dict]]) -> list[dict]:
    """The order of the day: the words, prepare and listen (lecture + the recording), type the answers, go over the
    answers (lecture + writing). A sitting needs questions of its own, so the preparing lecture carries the recording."""
    mine = next(s for s in sessions if s["title_vi"].startswith("Vận dụng"))
    listen = next(s for s in sessions if s["title_vi"].startswith("Nghe kỹ"))
    pre = {"title_vi": LISTEN_TITLES[0], "lecture": PRE, "check": list(listen["check"]),
           "can_do_vi": "Sau buổi này bạn biết đọc ghi chú trước, đoán loại từ cần điền, nhận ra ba bẫy của phần điền ghi chú và chép đúng từ trong bài, rồi làm 10 câu của bài nghe.",
           "use_vi": "Part 1 là phần dễ nhất của Listening; chuẩn bị trước giúp bạn không mất điểm oan vì bẫy và chính tả."}
    post = {"title_vi": LISTEN_TITLES[1], "lecture": POST, "check": list(mine["check"]),
            "can_do_vi": "Sau buổi này bạn giải thích được mỗi đáp án bằng đúng câu trong bài nghe và hiểu vì sao các lựa chọn dễ nhầm vẫn sai.",
            "use_vi": "Đối chiếu đáp án với lời thoại là cách nhanh nhất để lần sau nghe ra cách nói lại."}
    vocab = [s for s in sessions if s.get("lecture") in LECTURES]
    rest = [s for s in sessions if s is not mine and s is not listen and s not in vocab]
    sessions[:] = [*vocab, pre, *rest, post]
    for s in sessions:
        assert len(s["title_vi"]) <= 70, s["title_vi"]
    return sessions
