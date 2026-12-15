"""Week 4 · Day 7 (build day 47): listening again, "Transport survey" (Cambridge IELTS 18, Test 1, Listening Part 1,
questions 1-10), with new questions for the knowledge of four weeks (docs/WEEK4_PLAN.md, day 7).

The dialogue is the one of Week 1 Day 11 (build day 11, scripts/g1/day89.py), word for word: it is imported, not copied.
The questions are all new. The ten notes say the book's answers in another way (the learner must hear a new paraphrase);
then the articles and countable nouns of the recording (Week 4), the tenses of the recording (Weeks 1-3, and `would` for
what is not real, which prepares Week 5), and the ten answers typed under the exact-copy rule of Week 3.
Key of the book: 1 DW30 7YZ, 2 24th April, 3 dentist, 4 parking, 5 Claxby, 6 late, 7 evening, 8 supermarket,
9 pollution, 10 storage. The limit of the task is ONE WORD AND/OR A NUMBER, so 3 is dentist, never the dentist.
"""
from __future__ import annotations

from day89 import DAYS as _D89

C18 = "Cambridge IELTS 18, Test 1"

TURNS = [tuple(t) for t in _D89[11]["listening"][0]["turns"]]


def mc(prompt: str, right: str, wrong: list[str], why: str):
    return (prompt, right, wrong, why)


QS = [
    mc("Câu 1 · Code for her home address: ( )", "DW30 7YZ", ["DW30 7YS", "DW13 7YZ", "DV30 7YZ"],
       "`So next your postcode, please. – It's DW30 7YZ.` Ghi chú không nói `postcode` mà nói mã của địa chỉ nhà. "
       "Bẫy: chữ đọc gần giống nhau (Z và S, V và W) và hai chữ số đổi chỗ (30 và 13)."),
    mc("Câu 2 · Bus journey made on: ( )", "24th April", ["25th April", "24th May", "14th April"],
       "Người phỏng vấn nói `It's the 24th of April, isn't it?`; cô ngờ là ngày 25 rồi sửa lại: `No, actually, you're right.` "
       "Nghe đến hết lượt thoại mới chốt: đáp án là ngày người kia nói, không phải ngày cô đoán."),
    mc("Câu 3 · Main purpose of visit: an appointment at the ( )", "dentist", ["supermarket", "cinema", "golf club"],
       "`I did some shopping but the main reason I came here was to go to the dentist.` `main purpose` là cách nói khác của `main reason`; "
       "`appointment` khớp với `just a check-up`. Mua sắm chỉ là việc phụ. Ghi chú đã in sẵn `the`, nên chỉ điền dentist."),
    mc("Câu 4 · Gave up driving: hard to find ( )", "parking", ["storage", "a bus", "time"],
       "`I stopped driving in ages ago because parking was so difficult to find and it costs so much.` `gave up` = `stopped`; "
       "`hard to find` = `so difficult to find`. Bẫy: storage là thứ căn hộ của cô không có, ở cuối bài."),
    mc("Câu 5 · Waited at a stop on ( ) Street", "Claxby", ["Harborne", "Wells", "Claxton"],
       "`At the bus stop on Claxby Street.` rồi người phỏng vấn đánh vần `C-L-A-X-B-Y`. Harborne và Wells là hai nơi nói tới ở phần mã địa chỉ."),
    mc("Câu 6 · Problem with this morning's bus: it was ( )", "late", ["quick", "full", "early"],
       "`it's very convenient and quick when it's on time, but this morning it was late.` Chữ `but` báo hiệu lời phàn nàn; "
       "quick là lời khen đứng trước `but`."),
    mc("Câu 7 · Long waits for a bus in the ( )", "evening", ["morning", "day", "weekend"],
       "`any time I've been in town in the evening … you have to wait a long time for a bus`. Ban ngày cô không phàn nàn; "
       "cuối tuần là lúc chồng cô dùng ô tô. Ghi chú đã in sẵn `the`, nên chỉ điền evening."),
    mc("Câu 8 · Car mostly used for trips to the ( )", "supermarket", ["golf club", "city centre", "dentist"],
       "`Mainly just to go to the supermarket.` `mostly` = `mainly`. Golf club là chỗ chồng cô lái xe tới vào cuối tuần, không phải cô."),
    mc("Câu 9 · Avoids the city bikes because of the ( )", "pollution", ["traffic", "parking", "cost"],
       "`I'm not keen on cycling there because of all the pollution.` `avoids` là cách nói khác của `not keen on`. "
       "Bẫy: parking là lý do cô bỏ lái ô tô, không phải lý do cô không đạp xe."),
    mc("Câu 10 · No bike yet: the flat has no ( )", "storage", ["hall", "parking", "lift"],
       "`I live in a flat … and it doesn't have any storage`. `has no` = `doesn't have any`. Bẫy: hall là nơi cô sẽ phải để xe, "
       "không phải thứ căn hộ thiếu."),
]

SECTIONS: list[tuple] = [
    (47, "W7A", C18 + " · Listening Part 1 (mạo từ)", "Mạo từ và danh từ đếm được trong bài nghe",
     "Mỗi câu lấy từ bài nghe. Chọn từ đúng cho chỗ trống, đúng như người nói dùng; «không cần từ» nghĩa là không có mạo từ.",
     "choice", [
        "I stopped driving because ( ) was so difficult to find. | parking | parkings | a parking | `parking` (chỗ đỗ xe, việc đỗ xe nói chung) là danh từ không đếm được: không có `a`, không thêm -s. Muốn đếm thì nói `a parking space`.",
        "The flat doesn't have any ( ). | storage | storages | a storage | `storage` (chỗ chứa đồ) là danh từ không đếm được: không có dạng số nhiều, không đi với `a`. Đi sau `any` trong câu phủ định.",
        "I'm not keen on cycling there because of all the ( ). | pollution | pollutions | a pollution | `pollution` không đếm được, nên không có -s. `all the pollution` là toàn bộ sự ô nhiễm ở khu trung tâm mà cô đang nói tới.",
        "I started my journey at ( ) bus stop on Claxby Street. | the | a | không cần từ | Cô dùng `the`: tên phố đã xác định trạm nào, người nghe biết đúng trạm đó. Danh từ đếm được, đã xác định, nên dùng `the`.",
        "I would like to get ( ) bike. | a | the | không cần từ | Cô chưa có xe. `bike` đếm được, số ít, nói tới một chiếc bất kỳ, lần đầu nhắc tới: dùng `a`.",
        "I came ( ) bus. | by | by a | by the | Cụm chỉ phương tiện `by bus`, `by car`, `by bike` không có mạo từ. Có mạo từ khi nói tới một chiếc cụ thể: `on the bus`, `in my car`.",
        "Any time I've been in town in ( ) evening, I've had to wait. | the | an | không cần từ | Buổi trong ngày đi với `in the`: `in the morning`, `in the evening`. Khác với `at night`, không có mạo từ.",
        "The main reason I came here was to go to ( ) dentist. | the | không cần từ | an | `go to the dentist` là cụm cố định: chỗ khám nha sĩ quen của mình, không phải một nha sĩ bất kỳ. Tương tự: `go to the doctor`.",
        "Note: Main purpose of visit: an appointment at the ( ). Limit: ONE WORD AND/OR A NUMBER. | dentist | the dentist | a dentist | Ghi chú đã in sẵn `the` và đề chỉ cho một từ: viết `the dentist` là hai từ, bị chấm sai dù đúng ý. Có đề cho phép hai từ; đề này thì không.",
    ]),
    (47, "W7T", C18 + " · Listening Part 1 (thì)", "Thì của bốn tuần trong bài nghe",
     "Mỗi câu lấy từ bài nghe. Chọn dạng động từ đúng với ý của người nói: chỉ có một đáp án đúng.",
     "choice", [
        "My grandmother ( ) there when I was a kid. | lived | has lived | lives | `when I was a kid` là một khoảng thời gian đã qua và đã kết thúc: quá khứ đơn. Hiện tại hoàn thành không đi với một mốc quá khứ đã xác định.",
        "I ( ) driving ages ago. | stopped | have stopped | had stopped | `ago` luôn đi với quá khứ đơn: việc xảy ra cách đây bao lâu. Không dùng hiện tại hoàn thành với `ago`; quá khứ hoàn thành cần một mốc quá khứ khác để đứng trước.",
        "Any time I ( ) in town in the evening, I've noticed you have to wait a long time. | 've been | was being | am | Hiện tại hoàn thành chỉ trải nghiệm: những lần cô từng ở trong thành phố buổi tối, tính đến bây giờ. Mệnh đề sau cũng dùng `I've noticed`.",
        "I ( ) mainly use the bus during the day. | suppose | am supposing | supposed | `suppose` là động từ chỉ suy nghĩ, ý kiến: dùng hiện tại đơn, không dùng dạng tiếp diễn. Cô nói về thói quen hiện tại.",
        "I ( ) like to get a bike. | would | will | did | `would like` là muốn một cách lịch sự, cho điều mình chưa có. `will like` và `did like` không nói được ý muốn có một chiếc xe.",
        "It doesn't have any storage, so we ( ) to leave it in the hall. | 'd have | 've had | had had | Cô chưa có xe đạp: việc để xe ngoài hành lang là điều sẽ xảy ra nếu mua xe, chưa có thật. Dùng `would` (`we'd have to`). `'ve had to` là việc đã xảy ra rồi, sai ý.",
    ]),
    (47, "W7L", C18 + " · Listening Part 1, Questions 1–10 (gõ lại)", "Gõ đáp án: ghi chú mới về cuộc khảo sát giao thông (một từ và/hoặc một số)",
     "Sau khi nghe và chọn đáp án, gõ lại đúng như đề thật: chép đúng từ trong bài, đúng chính tả, giữ nguyên số nhiều, không thêm mạo từ đã in sẵn trong ghi chú.",
     "typed", [
        "Code for her home address: ( ㉠ ) | DW30 7YZ;DW307YZ;dw30 7yz | `It's DW30 7YZ.` Chép đúng từng chữ và số; Z không phải S, W không phải V.",
        "Bus journey made on: ( ㉠ ) | 24th April;24 April;24th of April;April 24th;April 24 | `It's the 24th of April, isn't it?` rồi cô xác nhận `you're right`. Ngày 25 là ngày cô đoán sai.",
        "Main purpose of visit: an appointment at the ( ㉠ ) | dentist | `the main reason I came here was to go to the dentist`. `the` đã in sẵn: chỉ gõ một từ.",
        "Gave up driving: hard to find ( ㉠ ) | parking | `parking was so difficult to find`. Danh từ không đếm được: không thêm -s.",
        "Waited at a stop on ( ㉠ ) Street | Claxby | `At the bus stop on Claxby Street`, đánh vần `C-L-A-X-B-Y`. Viết hoa chữ đầu vì là tên phố.",
        "Problem with this morning's bus: it was ( ㉠ ) | late | `but this morning it was late`. Phàn nàn đứng sau `but`.",
        "Long waits for a bus in the ( ㉠ ) | evening | `any time I've been in town in the evening`. `the` đã in sẵn: chỉ gõ evening.",
        "Car mostly used for trips to the ( ㉠ ) | supermarket | `Mainly just to go to the supermarket.` Golf club là chỗ của chồng cô.",
        "Avoids the city bikes because of the ( ㉠ ) | pollution | `because of all the pollution`. Không đếm được: không thêm -s.",
        "No bike yet: the flat has no ( ㉠ ) | storage | `it doesn't have any storage`. Không đếm được: không thêm -s.",
    ]),
]

DAY = {
    "title": "Transport survey: new questions", "slug_title": "Transport survey new questions",
    "title_vi": "Nghe lại: Transport survey, câu hỏi mới",
    "goal": "Nghe lại một hội thoại Part 1 quen thuộc với câu hỏi hoàn toàn mới: nhận ra cách ghi chú nói lại đáp án, giải thích mạo từ và danh từ đếm được trong lời thoại, chọn đúng thì theo ý người nói, rồi gõ đáp án đúng giới hạn từ.",
    "can": ["Nhận ra đáp án khi ghi chú nói lại bằng chữ khác (main purpose, gave up, mostly, avoids).",
            "Giải thích vì sao parking, storage, pollution không có -s và không đi với a; vì sao by bus không có mạo từ còn in the evening thì có.",
            "Chọn đúng thì theo ý người nói: quá khứ đơn với ago và when I was a kid, hiện tại hoàn thành chỉ trải nghiệm, would cho điều chưa có thật.",
            "Gõ đáp án đúng giới hạn một từ: dentist, không phải the dentist."],
    "ielts": "Nghe lại một bài quen với câu hỏi mới cho thấy bạn hiểu lời thoại hay chỉ nhớ đáp án. Part 1 chấm từng chữ: thừa một mạo từ là mất điểm.",
    "source": C18 + ", Listening Part 1; từ vựng chọn từ bài nghe theo phương pháp của khóa học",
    "family": "Giao thông: khảo sát về đi lại trong thành phố",
    "recognize": set(),
    "editor": ("Bài nghe theo Cambridge IELTS 18, Test 1, Part 1, cùng lời thoại với Tuần 1 · Ngày 11 (lấy trực tiếp từ day89.py, không chép lại). "
               "Mười ghi chú mới diễn đạt lại theo cách khác, giữ đáp án của sách (DW30 7YZ, 24th April, dentist, parking, Claxby, late, evening, supermarket, pollution, storage); "
               "đáp án đã đối chiếu với lời thoại. Thêm mạo từ, danh từ đếm được và thì theo docs/WEEK4_PLAN.md (ngày 7). Bài giảng trước khi nghe dùng ví dụ tự đặt, không lộ đáp án."),
    "book": [("Cambridge IELTS 18", "10–11", "Bài nghe Transport survey, câu 1–10, câu hỏi mới (trong app: chọn đáp án, rồi gõ lại)", 10, 15)],
    "sittings": [
        ("Từ để nghe lại · khám răng, góp ý, căn hộ", [
            ("dentist", "N", "nha sĩ", "I go to the dentist twice a year.", "Tôi đi khám nha sĩ mỗi năm hai lần."),
            ("check-up", "N", "lần khám định kỳ", "The doctor said it was just a check-up.", "Bác sĩ nói đó chỉ là một lần khám định kỳ."),
            ("comment", "N", "lời nhận xét, lời góp ý", "Do you have any comments about the new timetable?", "Bạn có góp ý gì về lịch chạy xe mới không?"),
            ("floor", "N", "tầng (của tòa nhà)", "Our office is on the third floor.", "Văn phòng chúng tôi ở tầng ba."),
            ("hall", "N", "hành lang, sảnh", "Please leave your shoes in the hall.", "Vui lòng để giày ở hành lang."),
            ("keen", "A", "thích, hăng hái (keen on)", "My brother is very keen on football.", "Anh trai tôi rất thích bóng đá."),
        ]),
    ],
    "listening": [
        {"id": "L1", "title": "Transport survey, câu hỏi mới (Part 1, câu 1–10)",
         "instr": ("Nghe lại cuộc khảo sát giao thông. Lời thoại giống bài đã nghe ở Tuần 1, nhưng ghi chú và câu hỏi là mới: đọc ghi chú trước, nghe lại bao nhiêu lần cũng được. "
                   "Ở đây chọn đáp án đúng trước, bài sau gõ lại. Âm thanh do app đọc lại lời thoại."),
         "turns": TURNS, "qs": QS},
    ],
    "my": [
        {"vi": "Viết 3–5 câu về cách bạn đi lại trong thành phố: bạn thường đi bằng gì, bạn từng gặp chuyện gì, và bạn muốn có gì nếu có thể. Dùng ít nhất một cụm by + phương tiện, một danh từ không đếm được (traffic, parking, pollution...), một câu với would like.",
         "en": "Write 3–5 sentences about how you travel in your city: how you usually go, what has happened to you, and what you would like.",
         "model": "I usually go to work by bus because parking is expensive in the city centre. Last week the bus was late twice. I have never ridden a city bike, but I would like to get a bike next year."},
    ],
}
