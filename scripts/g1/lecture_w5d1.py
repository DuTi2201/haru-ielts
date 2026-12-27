"""Week 5 · Day 1 (build day 51): if as a plain "if" and conditional sentences; the zero and first conditionals. Two
lectures written by hand (lesson_audio.build_authored_lecture) and the day's sittings reshaped around them. Same format
as lecture_w4d1.py.

Sources: session 9 of the course, stages 5-6, and session 8, stages 1 and 3 (docs/WEEK5_PLAN.md, Day 1): if can be a
plain conjunction meaning "if" whose tenses follow the meaning, while a conditional sentence has a fixed pattern and sets
up a hypothesis; the zero conditional (present simple in both clauses) for things that are always true; the first
conditional (if + present simple, will + verb) for something that may happen in the future, "because nobody knows what
the future holds"; its variants from the book's table taught in session 8 (present continuous, present perfect or should
in the if-clause; should, can, might, imperatives in the main clause).
Corrections made before use (docs/WEEK5_PLAN.md, last section): the zero conditional also covers a person's habits, not
only science (2); "If I am a good student, I will get high scores" is replaced by an action (3); the present continuous in
the if-clause is for something in progress or arranged, not for "certainty" (4); the class example of if as a plain "if"
is replaced by sentences that show it (1), and if meaning "whether" is added, since it explains why will can follow if.
The book's exercise C sentences are not read out before the learner does them (going into town, find my wallet, Carol).

Narration: no single letter is read alone; the third-person ending is called "ét".

Pronunciations: Oxford Learner's Dictionaries, British English. A word without a checked entry has none.
"""

PRON = {
    "publish": "/ˈpʌblɪʃ/",
    "advertise": "/ˈædvətaɪz/",
    "subscribe": "/səbˈskraɪb/",
    "edit": "/ˈedɪt/",
    "inform": "/ɪnˈfɔːm/",
    "journalist": "/ˈdʒɜːnəlɪst/",
    "audience": "/ˈɔːdiəns/",
    "article": "/ˈɑːtɪkl/",
    "source": "/sɔːs/",
    "reader": "/ˈriːdə(r)/",
}

# a line under each word: how it is used, or what it is easily mixed up with
NOTES = {
    "publish": "publish a story / an article / a book: đăng lên báo hoặc xuất bản. Bị động: The article was published yesterday.",
    "advertise": "advertise a product / on TV / online. Danh từ: an advertisement (an advert, an ad).",
    "subscribe": "subscribe to a magazine / a channel: đăng ký để nhận đều đặn. Người đăng ký: a subscriber.",
    "edit": "Chỉnh sửa bài viết, ảnh, video trước khi đăng. Người làm việc này: an editor.",
    "inform": "inform somebody (of / about something): báo cho ai biết, trang trọng hơn tell.",
    "journalist": "Người viết tin cho báo, đài. Nghề: journalism.",
    "audience": "Danh từ chỉ cả nhóm người xem, người nghe: a large audience, a young audience.",
    "article": "Một bài trên báo hoặc trên mạng: an article about / on something.",
    "source": "Nơi tin tức hay thông tin đến từ đó: a reliable source (nguồn đáng tin), check the source.",
    "reader": "Người đọc một tờ báo, một cuốn sách: The magazine has two million readers.",
}

S1_WORDS = ["publish", "advertise", "subscribe", "edit", "inform"]
S2_WORDS = ["journalist", "audience", "article", "source", "reader"]

KINDS = [
    {"key": "i1", "head": "Chỉ là nếu", "en": "If you missed the news last night, here is a short summary.", "vi": "Quá khứ, hiện tại thật: chia như câu thường."},
    {"key": "i2", "head": "Câu điều kiện", "en": "If it rains tomorrow, we'll stay at home.", "vi": "Theo khuôn: hiện tại đơn cho ngày mai."},
    {"key": "i3", "head": "if là liệu", "en": "I don't know if the article is true.", "vi": "Câu hỏi gián tiếp, không phải câu điều kiện."},
]

ZERO = [
    {"key": "z1", "icon": "frozen", "head": "Sự thật khoa học", "en": "If you heat ice, it melts.", "vi": "Ai cũng đồng ý."},
    {"key": "z2", "icon": "tv", "head": "Cách một chiếc máy hoạt động", "en": "If you press this button, the TV turns on.", "vi": "Lần nào cũng vậy."},
    {"key": "z3", "icon": "phone", "head": "Thói quen của một người", "en": "If I read the news at night, I can't sleep.", "vi": "Luôn đúng với tôi."},
]

WHEN = [
    {"key": "w1", "head": "if", "en": "If you press this button, the TV turns on.", "vi": "Nếu bấm nút này, ti vi bật lên."},
    {"key": "w2", "head": "when", "en": "When you press this button, the TV turns on.", "vi": "Khi bấm nút này, ti vi bật lên."},
]

FIRST = [
    {"key": "f1", "head": "Mệnh đề if", "en": "If it rains tomorrow,", "vi": "Hiện tại đơn, dù nói về ngày mai."},
    {"key": "f2", "head": "Mệnh đề chính", "en": "we'll stay at home.", "vi": "will + động từ nguyên thể."},
    {"key": "f3", "head": "Đổi chỗ hai vế", "en": "We'll stay at home if it rains tomorrow.", "vi": "if đứng sau: thường không có dấu phẩy."},
]

NO_WILL = [
    {"key": "t1", "wrong": "If it will rain tomorrow, we'll stay at home.", "right": "If it rains tomorrow, we'll stay at home.", "why": "Mệnh đề if: hiện tại đơn."},
    {"key": "t2", "wrong": "I'll call you if I will hear any news.", "right": "I'll call you if I hear any news.", "why": "if đứng sau cũng vậy."},
    {"key": "t3", "wrong": "I don't know if Nam comes tomorrow.", "right": "I don't know if Nam will come tomorrow.", "why": "if nghĩa là liệu: nói về tương lai thì dùng will."},
]

VARIANTS = [
    {"key": "v1", "icon": "basket", "head": "Đang định làm", "en": "If you're going to the shops, get me a newspaper.", "vi": "Hiện tại tiếp diễn; vế sau là câu mệnh lệnh."},
    {"key": "v2", "icon": "checklist", "head": "Đã xong", "en": "If you've finished the article, you can go home.", "vi": "Hiện tại hoàn thành; vế sau dùng can."},
    {"key": "v3", "icon": "discuss", "head": "Lịch sự, ít khả năng", "en": "If you should need anything, just ask.", "vi": "should + động từ nguyên thể."},
    {"key": "v4", "icon": "bulb", "head": "Lời khuyên", "en": "If you're tired, you should take a break.", "vi": "should thay cho will."},
]

ANSWER = [
    {"key": "q1", "role": "Trả lời thẳng", "tense": "hiện tại đơn", "en": "I usually read the news on my phone.", "vi": "Tôi thường đọc tin trên điện thoại."},
    {"key": "q2", "role": "Thói quen", "tense": "loại 0", "en": "If I read the news at night, I can't sleep.", "vi": "Hễ đọc tin buổi tối là tôi mất ngủ."},
    {"key": "q3", "role": "Việc sẽ làm", "tense": "loại 1", "en": "If I see a strange story today, I'll check the source first.", "vi": "Nếu hôm nay gặp một tin lạ, tôi sẽ kiểm tra nguồn trước."},
    {"key": "q4", "role": "if đứng sau", "tense": "loại 1", "en": "I won't share it if I can't find the source.", "vi": "Tôi sẽ không chia sẻ nếu không tìm được nguồn."},
]

SITTING_1 = [
    {"kind": "title", "hook": "Câu có if mà một vế quá khứ, một vế hiện tại: sai ngữ pháp à?", "lines": [
        {"say": "Bạn đọc một câu trên trang tin: nếu tối qua bạn lỡ bản tin, đây là bản tóm tắt ngắn. Câu có chữ if, nhưng một vế ở quá khứ, một vế ở hiện tại. Câu này sai ngữ pháp, đúng không?", "show": "hook"},
        {"en": "If you missed the news last night, here is a short summary."},
        {"say": "Buổi này học hai việc: phân biệt chữ if chỉ có nghĩa là nếu với câu điều kiện, rồi học câu điều kiện loại 0."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Ranh giới", "title": "Chữ if và câu điều kiện là hai việc khác nhau",
     "data": {"cols": ["Kiểu", "Ví dụ", "Nghĩa là"], "rows": KINDS,
              "rule": "Thấy if mà cách chia động từ không khớp khuôn nào: kiểm xem đó có phải chỉ là nếu hoặc liệu không, đừng vội cho là sai."}, "lines": [
        {"say": "Có lúc if chỉ đơn giản là nếu, giống tiếng Việt. Khi đó, động từ chia như câu thường, theo đúng thời gian thật, không theo một khuôn nào.", "show": "i1"},
        {"en": "If you missed the news last night, here is a short summary.", "vi": "Nếu tối qua bạn lỡ bản tin, đây là bản tóm tắt ngắn.", "gap": True},
        {"say": "Tối qua là quá khứ thật, nên vế đầu ở quá khứ. Bản tóm tắt ở ngay đây, nên vế sau ở hiện tại. Câu hoàn toàn đúng."},
        {"say": "Câu điều kiện thì khác: nó đi theo một khuôn cố định, với cách chia thì riêng. Ví dụ ở câu sau, chuyện ngày mai mà vẫn dùng hiện tại đơn. Hôm nay học hai khuôn đầu tiên.", "show": "i2"},
        {"en": "If it rains tomorrow, we'll stay at home.", "vi": "Nếu mai trời mưa, chúng ta sẽ ở nhà.", "gap": True},
        {"say": "Chữ if còn một nghĩa nữa là liệu. Câu sau đây là một câu hỏi gián tiếp, không phải câu điều kiện.", "show": "i3"},
        {"en": "I don't know if the article is true.", "vi": "Tôi không biết liệu bài báo có đúng không.", "gap": True},
        {"say": "Vậy khi đọc hay nghe thấy if mà cách chia động từ không khớp khuôn nào, đừng vội cho là sai. Hãy kiểm xem đó có phải chỉ là nếu, hay là liệu.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Công thức", "title": "Loại 0: điều luôn đúng",
     "data": {"rows": ZERO, "rule": "Loại 0: If + hiện tại đơn, hiện tại đơn. Dùng cho điều luôn đúng: sự thật và thói quen."}, "lines": [
        {"say": "Khuôn thứ nhất là câu điều kiện loại 0. Cả hai vế đều ở hiện tại đơn. Loại này dùng cho điều luôn đúng. Đầu tiên là sự thật khoa học: làm nóng nước đá thì nó tan.", "show": "z1"},
        {"en": "If you heat ice, it melts.", "vi": "Nếu làm nóng nước đá thì nó tan.", "gap": True},
        {"say": "Chủ ngữ ở vế sau là ngôi thứ ba số ít, nên động từ thêm ét."},
        {"say": "Thứ hai là cách một chiếc máy hoạt động. Lần nào bấm nút, ti vi cũng bật lên.", "show": "z2"},
        {"en": "If you press this button, the TV turns on.", "vi": "Nếu bấm nút này, ti vi bật lên.", "gap": True},
        {"say": "Thứ ba, hay bị quên: thói quen luôn đúng với một người. Hễ đọc tin buổi tối là mất ngủ.", "show": "z3"},
        {"en": "If I read the news at night, I can't sleep.", "vi": "Hễ đọc tin buổi tối là tôi mất ngủ.", "gap": True},
        {"say": "Sự thật hay thói quen, miễn là luôn đúng, thì dùng loại 0, cả hai vế ở hiện tại đơn.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Mẹo kiểm tra", "title": "Thay if bằng when",
     "data": {"cols": ["Từ nối", "Câu", "Nghĩa"], "rows": WHEN,
              "rule": "Loại 0: thay if bằng when mà nghĩa không đổi."}, "lines": [
        {"say": "Có một mẹo để nhận ra loại 0: thử thay if bằng when.", "show": "w1"},
        {"say": "Nghĩa không đổi: lúc nào bấm nút, ti vi cũng bật.", "show": "w2"},
        {"en": "When you press this button, the TV turns on.", "vi": "Khi bấm nút này, ti vi bật lên.", "gap": True},
        {"say": "Thay được mà nghĩa vẫn vậy thì đó là điều luôn đúng, tức là loại 0.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "publish", "lines": [{"say": "Năm động từ của buổi này đều về truyền thông. Từ thứ nhất: đăng bài, xuất bản. Câu ví dụ là một câu loại 1, sẽ học ở buổi sau."}]},
    {"kind": "word", "headword": "advertise", "lines": [{"say": "Từ thứ hai: quảng cáo. Câu ví dụ là loại 0, vì đây là điều luôn đúng."}]},
    {"kind": "word", "headword": "subscribe", "lines": [{"say": "Từ thứ ba: đăng ký để nhận đều đặn, như một tờ tạp chí hay một kênh. Lại là loại 0."}]},
    {"kind": "word", "headword": "edit", "lines": [{"say": "Từ thứ tư: chỉnh sửa bài viết, ảnh hay video trước khi đăng."}]},
    {"kind": "word", "headword": "inform", "lines": [{"say": "Từ cuối: thông báo cho ai biết, trang trọng hơn tell."}]},
    {"kind": "recap", "lines": [
        {"say": "Câu có if mà một vế quá khứ, một vế hiện tại vẫn có thể đúng, vì if ở đó chỉ là nếu. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ của buổi này, rồi làm bài.", "lines": [
        {"say": "Hết buổi một. Bạn học các thẻ và từ trong app, rồi làm bài. Buổi hai học câu điều kiện loại 1 và các biến thể của nó.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "Mai trời mưa: sau if có cần will không?", "lines": [
        {"say": "Bạn hẹn bạn bè: nếu mai trời mưa, cả nhóm sẽ ở nhà. Nhiều người đặt will ngay sau chữ if, vì mưa là chuyện ngày mai. Viết vậy có đúng không?", "show": "hook"},
        {"say": "Buổi này học câu điều kiện loại 1, rồi các biến thể của khuôn này."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Công thức", "title": "Loại 1: việc có thể xảy ra",
     "data": {"cols": ["Phần", "Ví dụ", "Quy tắc"], "rows": FIRST,
              "rule": "Loại 1: If + hiện tại đơn, will + V. Một việc có thể xảy ra trong tương lai."}, "lines": [
        {"say": "Câu điều kiện loại 1 nói về một việc có thể xảy ra trong tương lai. Tương lai thì không ai biết trước, nên người nói coi đó là việc có thể xảy ra thật. Mệnh đề if dùng hiện tại đơn, kể cả khi nói về ngày mai.", "show": "f1"},
        {"say": "Mệnh đề chính dùng will cộng động từ nguyên thể.", "show": "f2"},
        {"en": "If it rains tomorrow, we'll stay at home.", "vi": "Nếu mai trời mưa, chúng ta sẽ ở nhà.", "gap": True},
        {"say": "Hai vế đổi chỗ được. Khi if đứng sau thì thường bỏ dấu phẩy.", "show": "f3"},
        {"en": "We'll stay at home if it rains tomorrow.", "vi": "Chúng ta sẽ ở nhà nếu mai trời mưa.", "gap": True},
        {"say": "Nhớ khuôn này: if đi với hiện tại đơn, vế còn lại đi với will.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "fix_pairs", "eyebrow": "Lỗi hay gặp", "title": "Không dùng will sau if",
     "data": {"rows": NO_WILL, "rule": "Câu điều kiện: không dùng will sau if. Khi if nghĩa là liệu: dùng will cho tương lai được."}, "lines": [
        {"say": "Quay lại câu hỏi đầu buổi. Đặt will ngay sau chữ if là lỗi rất hay gặp của người Việt, vì trong đầu ta đang nghĩ tới ngày mai. Câu đúng chỉ cần hiện tại đơn.", "show": "t1"},
        {"say": "Khi if đứng sau cũng vậy.", "show": "t2"},
        {"en": "I'll call you if I hear any news.", "vi": "Tôi sẽ gọi cho bạn nếu nghe được tin gì.", "gap": True},
        {"say": "Nhưng nhớ buổi trước: khi if nghĩa là liệu, câu không còn là câu điều kiện, nên nói về tương lai thì dùng will.", "show": "t3"},
        {"en": "I don't know if Nam will come tomorrow.", "vi": "Tôi không biết liệu ngày mai Nam có đến không.", "gap": True},
        {"say": "Câu điều kiện thì không có will đứng sau chữ if. Khi if nghĩa là liệu thì có.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Mở rộng", "title": "Các biến thể của loại 1",
     "data": {"rows": VARIANTS, "rule": "Mệnh đề if còn ở hiện tại thì câu không phải loại 2: should, can, might hay câu mệnh lệnh chỉ đứng thay cho will."}, "lines": [
        {"say": "Khuôn loại 1 có vài biến thể, mỗi biến thể thay một phần của khuôn. Thứ nhất: việc đang định làm thì mệnh đề if dùng hiện tại tiếp diễn. Vế sau ở đây là một câu mệnh lệnh, không cần will.", "show": "v1"},
        {"en": "If you're going to the shops, get me a newspaper.", "vi": "Nếu bạn ra cửa hàng thì mua giúp mình tờ báo.", "gap": True},
        {"say": "Thứ hai: việc đã xong thì dùng hiện tại hoàn thành. Vế sau dùng can thay cho will.", "show": "v2"},
        {"en": "If you've finished the article, you can go home.", "vi": "Nếu đọc xong bài báo rồi thì bạn có thể về.", "gap": True},
        {"say": "Thứ ba: thêm should vào mệnh đề if để nói lịch sự, giống nếu chẳng may hay nếu lỡ trong tiếng Việt. Sau should là động từ nguyên thể.", "show": "v3"},
        {"en": "If you should need anything, just ask.", "vi": "Nếu có cần gì thì cứ hỏi.", "gap": True},
        {"say": "Thứ tư: ở vế chính, dùng should để khuyên, đứng thay cho will. Might, can hay have to cũng thay được.", "show": "v4"},
        {"en": "If you're tired, you should take a break.", "vi": "Nếu mệt thì bạn nên nghỉ một lát.", "gap": True},
        {"say": "Thấy might, hoặc thấy should, đừng vội nghĩ là loại 2. Mệnh đề if còn ở hiện tại thì các từ đó chỉ đứng thay cho will.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "journalist", "lines": [{"say": "Trước câu Speaking, học năm danh từ về báo chí. Từ thứ nhất: nhà báo."}]},
    {"kind": "word", "headword": "audience", "lines": [{"say": "Từ thứ hai: khán giả, người xem, người nghe. Từ này chỉ cả một nhóm người."}]},
    {"kind": "word", "headword": "article", "lines": [{"say": "Từ thứ ba: một bài báo. Âm đầu là nguyên âm, nên nói một bài báo là an article, như đã học ở tuần trước."}]},
    {"kind": "word", "headword": "source", "lines": [{"say": "Từ thứ tư: nguồn tin. Câu ví dụ có if đứng sau, nên không có dấu phẩy."}]},
    {"kind": "word", "headword": "reader", "lines": [{"say": "Từ cuối: độc giả, người đọc một tờ báo hay một cuốn sách."}]},
    {"kind": "scene", "visual": "speaking_answer", "eyebrow": "IELTS Speaking Part 1", "title": "Thói quen thì loại 0, việc sẽ làm thì loại 1",
     "data": {"question": "How do you usually get the news?", "question_vi": "Bạn thường đọc tin bằng cách nào?",
              "short": "On my phone.", "parts": ANSWER,
              "rule": "Điều luôn đúng với bạn: loại 0. Việc bạn sẽ làm: loại 1. Mệnh đề if luôn ở hiện tại đơn, không có will."}, "lines": [
        {"say": "Giám khảo hỏi bạn thường đọc tin bằng cách nào."},
        {"en": "How do you usually get the news?", "show": "q"},
        {"say": "Chỉ đáp vài chữ thì quá ngắn.", "show": "short"},
        {"say": "Câu một: trả lời thẳng câu hỏi."},
        {"en": "I usually read the news on my phone.", "vi": "Tôi thường đọc tin trên điện thoại.", "gap": True, "show": "q1"},
        {"say": "Câu hai: một thói quen luôn đúng với bạn, nên dùng loại 0."},
        {"en": "If I read the news at night, I can't sleep.", "vi": "Hễ đọc tin buổi tối là tôi mất ngủ.", "gap": True, "show": "q2"},
        {"say": "Câu ba: việc bạn sẽ làm nếu hôm nay gặp một tin lạ. Đây là một lần cụ thể sắp tới, nên dùng loại 1."},
        {"en": "If I see a strange story today, I'll check the source first.", "vi": "Nếu hôm nay gặp một tin lạ, tôi sẽ kiểm tra nguồn trước.", "gap": True, "show": "q3"},
        {"say": "Câu bốn: thêm một câu loại 1, lần này if đứng sau."},
        {"en": "I won't share it if I can't find the source.", "vi": "Tôi sẽ không chia sẻ nếu không tìm được nguồn.", "gap": True, "show": "q4"},
        {"say": "Điều luôn đúng với bạn dùng loại 0. Việc bạn sẽ làm dùng loại 1. Mệnh đề if luôn ở hiện tại đơn. Hãy viết lại bốn câu này cho đúng với chính bạn.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Mai trời mưa: sau if vẫn dùng hiện tại đơn, không dùng will. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: học thẻ và từ, làm bài, rồi buổi 3 để xếp câu, nghe chép và viết.", "lines": [
        {"say": "Hết phần giảng của ngày một. Bạn học các thẻ và từ trong app, làm bài, rồi sang buổi ba để xếp câu, nghe chép và viết về cách bạn đọc tin mỗi ngày.", "show": "title"},
    ]},
]

RUBRIC = [
    {"criterion_vi": "Đúng đề, nội dung là của chính bạn", "max": 1, "note_vi": "Fluency and coherence"},
    {"criterion_vi": "Thói quen hay điều luôn đúng: loại 0; việc sẽ làm: loại 1; có một câu if đứng sau", "max": 2, "note_vi": "Grammatical range"},
    {"criterion_vi": "Mệnh đề if ở hiện tại đơn, không có will; ét ở ngôi thứ ba số ít; dấu phẩy khi if đứng đầu", "max": 2, "note_vi": "Grammatical accuracy"},
]


def reshape(sessions: list[dict], exercise_ids: list[str], card_of: dict[str, int]) -> list[dict]:
    """Sitting 1 teaches cards 1-2 (if as a plain "if", the zero conditional) with five verbs; sitting 2 cards 3-4 (the
    first conditional and its variants) with five nouns; the production work (build, type, dictation, writing) is a third
    sitting without a lecture."""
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
    s1["title_vi"] = "Buổi 1 · if chỉ là nếu, câu điều kiện loại 0"
    s2["title_vi"] = "Buổi 2 · câu điều kiện loại 1 và các biến thể"
    s1["can_do_vi"] = "Sau buổi này bạn nhận ra khi nào if chỉ là nếu hoặc liệu, và dùng loại 0 cho điều luôn đúng: sự thật và thói quen."
    s2["can_do_vi"] = "Sau buổi này bạn dùng loại 1 cho việc có thể xảy ra, không đặt will sau if, và dùng được hiện tại tiếp diễn, hiện tại hoàn thành, should hay câu mệnh lệnh trong khuôn này."
    s3 = {
        "title_vi": "Buổi 3 · vận dụng: xếp câu, gõ, nghe chép, viết",
        "can_do_vi": "Sau buổi này bạn tự xếp và gõ đúng câu loại 0 và loại 1, nghe chép được câu điều kiện rồi viết vài câu về cách bạn đọc tin.",
        "use_vi": s1["use_vi"],
        "vocab": [],
        "check": moved,
    }
    assert set(s1["check"] + s2["check"] + moved) <= set(exercise_ids)
    return [s1, s2, s3] + rest
