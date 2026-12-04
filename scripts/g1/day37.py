"""Week 3 · Day 7 (build day 37): careful listening, "Working at Milo's Restaurants" (Cambridge IELTS 18, Test 2,
Listening Part 1, questions 1-10; questions pp. 32-33, audioscript pp. 104-105, key p. 121).

A recruitment adviser (the woman) talks to someone looking for restaurant work (the man): the benefits of the company
(1-3), what kind of person it wants (4-5), and two vacancies (6-10). The script is the book's, word for word (its last
turn is cut off in the book, so it is here); the app reads it with two synthetic voices (M = the man, F = the woman),
as on Week 1 Day 11 (Part 1, notes).

The method follows the course's listening work (Week 1 syllabus: read the questions first and guess how they may be
said; the answer table "paraphrase, traps"; session 3: go over only the right answer so a wrong one does not stay in the
memory) and session 6's rule for filling a gap (copy the exact word of the text, plural included; read the words round the
gap to know what kind of word fits). As on Week 1 Day 11 the learner first chooses the answer of each note (10 items,
three wrong options that the recording makes tempting), then types it as in the real test (one word, or one word and/or a
number).
Key (book p. 121): 1 training, 2 discount, 3 taxi, 4 service, 5 English, 6 Wivenhoe, 7 equipment, 8 9.75, 9 deliveries,
10 Sunday.
"""
from __future__ import annotations

C18 = "Cambridge IELTS 18, Test 2"

TURNS = [
    ("F", "So, I understand you're interested in restaurant work?",
     "Vậy là tôi hiểu anh quan tâm đến công việc nhà hàng?"),
    ("M", "Yes. I've got a bit of experience and I can provide references.",
     "Vâng. Tôi có một chút kinh nghiệm và có thể cung cấp thư giới thiệu."),
    ("F", "That's good. I can check all that later. Now, Milo's Restaurants have some vacancies at the moment. They're a really good company to work for. Lots of benefits.",
     "Tốt quá. Chuyện đó tôi sẽ kiểm tra sau. Bây giờ, chuỗi nhà hàng Milo's đang có một số vị trí tuyển dụng. Đó là một công ty rất tốt để làm việc, có nhiều phúc lợi."),
    ("M", "Oh right.", "À vâng."),
    ("F", "Yes. They've got a very good reputation for looking after staff. For example, all employees get training – even temporary staff.",
     "Vâng. Họ có tiếng rất tốt về việc chăm lo cho nhân viên. Ví dụ, mọi nhân viên đều được đào tạo, kể cả nhân viên tạm thời."),
    ("M", "Oh really? That's quite unusual, isn't it?", "Thật à? Như vậy khá hiếm, đúng không?"),
    ("F", "Certainly is.", "Đúng là hiếm."),
    ("M", "And do staff get free uniforms too?", "Còn nhân viên có được phát đồng phục miễn phí không?"),
    ("F", "Um ... you just need to wear a white T-shirt and black trousers, it says here. So I guess not ... But another benefit of working for a big company like this is that you can get a discount at any of their restaurants.",
     "Ừm... ở đây ghi là anh chỉ cần mặc áo phông trắng và quần đen. Nên chắc là không... Nhưng một phúc lợi khác khi làm cho một công ty lớn như thế này là anh được giảm giá ở bất kỳ nhà hàng nào của họ."),
    ("M", "Even at weekends?", "Cả vào cuối tuần ạ?"),
    ("F", "No, but you'll be working then anyway.", "Không, nhưng dù sao anh cũng sẽ đi làm vào lúc đó."),
    ("M", "Oh yes. I suppose so. Most of their restaurants are in the city centre, aren't they? So, easy to get to by bus?",
     "À đúng. Chắc vậy. Phần lớn nhà hàng của họ ở trung tâm thành phố, đúng không? Vậy đi xe buýt tới đó dễ chứ?"),
    ("F", "Yes. That's right. But if you have to do a late shift and finish work after midnight, the company will pay for you to get a taxi home.",
     "Vâng, đúng vậy. Nhưng nếu anh phải làm ca muộn và tan làm sau nửa đêm, công ty sẽ trả tiền để anh đi taxi về nhà."),
    ("M", "I probably won't need one. I think I'd use my bike.", "Chắc tôi sẽ không cần. Tôi nghĩ tôi sẽ đi xe đạp."),
    ("F", "OK. Now, they do have some quite specific requirements for the kind of person they're looking for. Milo's is a young, dynamic company and they're really keen on creating a strong team. It's really important that you can fit in and get on well with everyone.",
     "Được rồi. Bây giờ, họ có một số yêu cầu khá cụ thể về kiểu người họ tìm. Milo's là một công ty trẻ, năng động, và họ rất chú trọng xây dựng một đội ngũ mạnh. Điều rất quan trọng là anh hòa nhập được và hòa thuận với mọi người."),
    ("M", "Yeah. I've got no problem with that. It sounds good, actually. The last place I worked for was quite demanding too. We had to make sure we gave a really high level of service.",
     "Vâng. Tôi không có vấn đề gì với chuyện đó. Nghe cũng hay đấy chứ. Nơi tôi làm gần nhất cũng khá khắt khe. Chúng tôi phải đảm bảo cung cấp dịch vụ ở mức rất cao."),
    ("F", "That's good to hear because that will be equally important at Milo's. I know they want people who have an eye for detail.",
     "Vậy thì tốt, vì điều đó cũng quan trọng không kém ở Milo's. Tôi biết họ muốn những người tinh ý với chi tiết."),
    ("M", "That's fine. I'm very used to working in that kind of environment.",
     "Được thôi. Tôi rất quen với môi trường làm việc như vậy."),
    ("F", "Perfect. So the only other thing that's required is good communication skills, so you'll need to have a certificate in English.",
     "Tuyệt. Vậy yêu cầu duy nhất còn lại là kỹ năng giao tiếp tốt, nên anh sẽ cần có chứng chỉ tiếng Anh."),
    ("M", "Sure.", "Chắc chắn rồi."),
    ("F", "OK. Let's have a look at the current job vacancies at Milo's. The first one is in Wivenhoe Street.",
     "Được rồi. Ta xem các vị trí đang tuyển ở Milo's. Vị trí đầu tiên ở phố Wivenhoe."),
    ("M", "Sorry, where?", "Xin lỗi, ở đâu ạ?"),
    ("F", "Wivenhoe. W-I-V-E-N-H-O-E. It's quite central, just off Cork Street.",
     "Wivenhoe. W-I-V-E-N-H-O-E. Khá gần trung tâm, ngay cạnh phố Cork."),
    ("M", "Oh right.", "À vâng."),
    ("F", "They're looking for a breakfast supervisor.", "Họ đang tìm một người giám sát ca bữa sáng."),
    ("M", "That would be OK.", "Vậy thì được."),
    ("F", "So you're probably familiar with the kind of responsibilities involved. Obviously checking that all the portions are correct, etc., and then things like checking all the procedures for cleaning the equipment are being followed.",
     "Vậy chắc anh quen với những trách nhiệm của vị trí này. Dĩ nhiên là kiểm tra các suất ăn đều đúng quy cách, v.v., rồi những việc như kiểm tra mọi quy trình vệ sinh thiết bị có đang được tuân thủ."),
    ("M", "OK. And what about the salary? In my last job I was getting £9.50 per hour. I was hoping to get a bit more than that.",
     "Vâng. Còn lương thì sao ạ? Ở công việc trước tôi nhận 9,50 bảng một giờ. Tôi hy vọng được hơn một chút."),
    ("F", "Well, to begin with, you'd be getting £9.75 but that goes up to £11.25 after three months.",
     "Ừ, lúc đầu anh sẽ nhận 9,75 bảng, nhưng sau ba tháng sẽ tăng lên 11,25 bảng."),
    ("M", "That's not too bad. And I suppose it's a very early start?", "Cũng không tệ. Và chắc là bắt đầu rất sớm?"),
    ("F", "Mmm. That's the only unattractive thing about this job. But then you have the afternoons and evenings free. So the restaurant starts serving breakfast from 7 a.m. And you'd have to be there at 5.30 to set everything up. But you'd be finished at 12.30.",
     "Ừm. Đó là điểm duy nhất kém hấp dẫn của công việc này. Nhưng đổi lại anh rảnh cả buổi chiều và buổi tối. Nhà hàng bắt đầu phục vụ bữa sáng từ bảy giờ. Anh phải có mặt lúc 5 giờ 30 để chuẩn bị mọi thứ. Nhưng 12 giờ 30 là anh xong."),
    ("M", "Mmm. Well, as you say, there are advantages to that.", "Ừm. Vâng, như chị nói, như vậy cũng có cái lợi."),
    ("F", "Now, you might also be interested in the job at the City Road branch. That's for a junior chef, so again a position of responsibility.",
     "Bây giờ, có thể anh cũng quan tâm đến công việc ở chi nhánh City Road. Đó là vị trí phụ bếp, nên cũng là một vị trí có trách nhiệm."),
    ("M", "I might prefer that, actually.", "Thật ra tôi có thể thích việc đó hơn."),
    ("F", "Right, well obviously this role would involve supporting the sous chef and other senior staff. And you'd be responsible for making sure there's enough stock each week – and sorting out all the deliveries.",
     "Được, dĩ nhiên vai trò này gồm hỗ trợ bếp phó và các nhân viên cấp cao khác. Và anh sẽ chịu trách nhiệm đảm bảo mỗi tuần đủ hàng trong kho, và sắp xếp tất cả các đợt giao hàng."),
    ("M", "I've never done that before, but I imagine it's fairly straightforward, once you get the hang of it.",
     "Tôi chưa từng làm việc đó, nhưng tôi nghĩ cũng khá đơn giản, một khi đã quen tay."),
    ("F", "Yes, and you'd be working alongside more experienced staff to begin with, so I'm sure it wouldn't be a problem. The salary's slightly higher here. It's an annual salary of £23,000.",
     "Vâng, và lúc đầu anh sẽ làm cùng những nhân viên nhiều kinh nghiệm hơn, nên tôi chắc sẽ không thành vấn đề. Lương ở đây cao hơn một chút. Đó là mức lương năm 23.000 bảng."),
    ("M", "Right.", "Vâng."),
    ("F", "I know that if they like you, it's likely you'll be promoted quite quickly. So that's worth thinking about.",
     "Tôi biết nếu họ ưng anh, nhiều khả năng anh sẽ được thăng chức khá nhanh. Nên cũng đáng để cân nhắc."),
    ("M", "Yes. It does sound interesting. What are the hours like?", "Vâng. Nghe thú vị đấy. Giờ làm thế nào ạ?"),
    ("F", "The usual, I think. There's a lot of evening and weekend work, but they're closed on Mondays. But you do get one Sunday off every four weeks. So would you like me to send off your ...",
     "Bình thường, tôi nghĩ vậy. Có nhiều ca buổi tối và cuối tuần, nhưng họ đóng cửa vào thứ Hai. Và cứ bốn tuần anh được nghỉ một ngày Chủ nhật. Vậy anh có muốn tôi gửi đi..."),
]


def mc(prompt: str, right: str, wrong: list[str], why: str):
    return (prompt, right, wrong, why)


QS = [
    mc("Câu 1 · Phúc lợi: ( ) provided for all staff", "training", ["uniforms", "references", "meals"],
       "`all employees get training – even temporary staff`: training được cung cấp cho mọi nhân viên (`all staff` = `all employees`). "
       "Bẫy: uniforms là điều anh ấy hỏi, và chị trả lời `I guess not`; references là việc anh ấy sẽ cung cấp, không phải công ty."),
    mc("Câu 2 · Phúc lợi: ( ) during weekdays at all Milo's Restaurants", "discount", ["bonus", "holiday", "overtime"],
       "`you can get a discount at any of their restaurants` (`all Milo's Restaurants` = `any of their restaurants`). Anh hỏi `Even at weekends?` và chị đáp `No`, "
       "nên chỉ giảm giá vào ngày thường (`during weekdays`). Nghe hết cả hai lượt thoại trước khi chốt."),
    mc("Câu 3 · Phúc lợi: ( ) provided after midnight", "taxi", ["bus", "bike", "meal"],
       "`after midnight, the company will pay for you to get a taxi home`: công ty trả tiền (`provided`) cho taxi. Bẫy: bus là cách đến nhà hàng; "
       "bike là điều anh ấy tự định dùng (`I think I'd use my bike`), không phải công ty cung cấp."),
    mc("Câu 4 · Người cần có: must care about maintaining a high standard of ( )", "service", ["detail", "teamwork", "hygiene"],
       "Anh nói nơi làm trước phải `give a really high level of service`; chị đáp `that will be equally important at Milo's`: tiêu chuẩn cao về service. "
       "Bẫy: detail là một yêu cầu khác (`an eye for detail`); teamwork là yêu cầu ở câu đứng trước (`a strong team`)."),
    mc("Câu 5 · Người cần có: must have a qualification in ( )", "English", ["communication", "catering", "management"],
       "`you'll need to have a certificate in English` (`qualification` = `certificate`). Bẫy: `good communication skills` là lý do, không phải môn của chứng chỉ."),
    mc("Câu 6 · Vị trí đầu tiên ở ( ) Street", "Wivenhoe", ["Cork", "Milo", "City"],
       "`The first one is in Wivenhoe Street`, rồi chị đánh vần `W-I-V-E-N-H-O-E`. Bẫy: Cork Street chỉ là phố bên cạnh (`just off Cork Street`); City Road là chi nhánh của việc thứ hai."),
    mc("Câu 7 · Trách nhiệm: making sure ( ) is clean", "equipment", ["portions", "procedures", "uniforms"],
       "`checking all the procedures for cleaning the equipment are being followed`: thứ phải sạch là equipment. Bẫy: portions (suất ăn) chỉ phải đúng quy cách; "
       "procedures là thứ được tuân thủ, không phải thứ được làm sạch. Cũng để ý: chỗ trống đi với `is`, nên cần danh từ số ít."),
    mc("Câu 8 · Lương khởi điểm: £ ( ) per hour", "9.75", ["9.50", "11.25", "23,000"],
       "`to begin with, you'd be getting £9.75`. Bẫy ba con số: 9.50 là lương ở công việc cũ của anh; 11.25 là mức sau ba tháng (`goes up to`); 23,000 là lương năm của việc thứ hai."),
    mc("Câu 9 · Trách nhiệm: maintaining stock and organising ( )", "deliveries", ["orders", "shifts", "staff"],
       "`making sure there's enough stock each week – and sorting out all the deliveries` (`organising` = `sorting out`). Khi gõ lại, giữ đúng số nhiều: deliveries."),
    mc("Câu 10 · Điều kiện: no work on a ( ) once a month", "Sunday", ["Monday", "Saturday", "Friday"],
       "`they're closed on Mondays. But you do get one Sunday off every four weeks` (`once a month` = `every four weeks`). Bẫy: thứ Hai là ngày nhà hàng đóng cửa mọi tuần, không phải ngày nghỉ mỗi tháng một lần; Saturday sai vì cuối tuần vẫn phải làm (`a lot of evening and weekend work`)."),
]

SECTIONS: list[tuple] = [
    (37, "LT", C18 + " · Listening Part 1, Questions 1–10 (gõ lại)", "Gõ đáp án: ghi chú về công việc ở Milo's Restaurants (một từ, hoặc một từ và/hoặc một số)",
     "Sau khi nghe và chọn đáp án ở bài nghe, gõ lại từ đúng như trong đề thật: chép đúng từ trong bài, đúng chính tả, giữ nguyên số nhiều. Câu 8 gõ con số (dấu £ đã in sẵn trong ghi chú).",
     "typed", [
        "( ㉠ ) provided for all staff | training | `all employees get training – even temporary staff`. Chữ quanh chỗ trống: sau là `provided`, trước là đầu dòng: cần một danh từ chỉ thứ được cung cấp.",
        "( ㉠ ) during weekdays at all Milo's Restaurants | discount | `you can get a discount at any of their restaurants`; cuối tuần thì không (`Even at weekends? No`).",
        "( ㉠ ) provided after midnight | taxi | `after midnight, the company will pay for you to get a taxi home`.",
        "Must care about maintaining a high standard of ( ㉠ ). | service | `a really high level of service`; chị xác nhận `that will be equally important at Milo's`. Sau `standard of` cần một danh từ.",
        "Must have a qualification in ( ㉠ ). | English | `you'll need to have a certificate in English`. Viết hoa chữ E như trong bài (tên ngôn ngữ).",
        "Location: ( ㉠ ) Street | Wivenhoe | `The first one is in Wivenhoe Street`. Chị đánh vần `W-I-V-E-N-H-O-E`: ghép đúng từng chữ cái.",
        "Making sure ( ㉠ ) is clean | equipment | `checking all the procedures for cleaning the equipment are being followed`. `is clean` là số ít, nên equipment (không đếm được), không phải procedures.",
        "Starting salary: £ ( ㉠ ) per hour | 9.75;£9.75 | `to begin with, you'd be getting £9.75`. Hai con số còn lại là bẫy: 9.50 (việc cũ) và 11.25 (sau ba tháng).",
        "Maintaining stock and organising ( ㉠ ) | deliveries | `sorting out all the deliveries`. Giữ nguyên số nhiều: `delivery` là sai dạng từ.",
        "No work on a ( ㉠ ) once a month | Sunday | `you do get one Sunday off every four weeks`. Thứ Hai là ngày nhà hàng đóng cửa mỗi tuần.",
    ]),
]

DAY = {
    "title": "Working at Milo's Restaurants", "slug_title": "Working at Milo's Restaurants",
    "title_vi": "Nghe kỹ: Working at Milo's Restaurants",
    "goal": "Nghe kỹ một hội thoại Part 1 về việc làm (điền ghi chú): đọc ghi chú trước và đoán loại từ cần điền, nhận ra bẫy phủ định và hai con số, rồi chép đúng từ trong bài, kể cả số nhiều.",
    "can": ["Đọc ghi chú trước, đoán loại từ từ chữ quanh chỗ trống và đoán cách bài nghe nói lại.",
            "Nhận ra bẫy: câu hỏi bị phủ định (`I guess not`), con số cũ và con số mới, ngày nghỉ mỗi tuần và mỗi tháng.",
            "Gõ đáp án đúng như đề thật: một từ hoặc một con số, giữ nguyên số nhiều, đúng chính tả.",
            "Nghe người nói đánh vần một tên riêng và ghép đúng chữ cái."],
    "ielts": "Part 1 là phần dễ nhất của Listening, nên mỗi câu sai ở đây là điểm mất oan. Quy tắc: đoán loại từ trước khi nghe, chép đúng từ trong bài, nghe hết lượt thoại rồi mới chốt đáp án.",
    "source": C18 + ", Listening Part 1; từ vựng chọn từ bài nghe theo phương pháp của khóa học",
    "family": "Việc làm: tuyển dụng ở nhà hàng",
    "recognize": {"straightforward"},
    "editor": ("Bài nghe theo Cambridge IELTS 18, Test 2, Part 1 (đề trang 32–33, script trang 104–105, đáp án trang 121). Lời thoại đúng script của sách "
               "(lượt cuối trong sách bị cắt ngay chỗ hết phần nghe); app đọc lại bằng hai giọng tổng hợp. Như Part 1 ở Tuần 1: chọn đáp án trước (10 câu, "
               "mỗi câu ba phương án sai lấy từ chính bài nghe), rồi gõ lại như đề thật. Quy tắc điền ghi chú theo Buổi 6: chép đúng từ trong bài, kể cả số nhiều."),
    "book": [("Cambridge IELTS 18", "32–33", "Bài nghe Working at Milo's Restaurants, câu 1–10 (trong app: chọn đáp án, rồi gõ lại)", 10, 15)],
    "sittings": [
        ("Từ để nghe trước · phúc lợi và yêu cầu", [
            ("provide", "V", "cung cấp", "The hotel provides parking for all its guests.", "Khách sạn cung cấp chỗ đậu xe cho mọi khách."),
            ("vacancy", "N", "chỗ trống, vị trí đang tuyển", "There is a vacancy for a receptionist.", "Đang có một vị trí tuyển lễ tân."),
            ("reputation", "N", "danh tiếng, tiếng tăm", "The hotel has a good reputation.", "Khách sạn có tiếng tốt."),
            ("requirement", "N", "yêu cầu, điều kiện bắt buộc", "A degree is a requirement for this job.", "Bằng đại học là điều kiện bắt buộc của công việc này."),
            ("reference", "N", "thư giới thiệu, người giới thiệu", "My last manager wrote me a reference.", "Quản lý cũ của tôi đã viết cho tôi một thư giới thiệu."),
            ("employee", "N", "người được thuê, nhân viên", "Every employee gets a free lunch.", "Mọi nhân viên đều được ăn trưa miễn phí."),
            ("demanding", "A", "đòi hỏi cao, khắt khe", "She has a demanding job.", "Cô ấy có một công việc đòi hỏi rất cao."),
        ]),
        ("Từ để nghe trước · các vị trí tuyển dụng", [
            ("supervisor", "N", "người giám sát", "The supervisor checks the work every morning.", "Người giám sát kiểm tra công việc mỗi sáng."),
            ("responsibility", "N", "trách nhiệm, nhiệm vụ", "Her main responsibility is training new staff.", "Trách nhiệm chính của cô ấy là đào tạo nhân viên mới."),
            ("portion", "N", "phần, suất (ăn)", "The portions at this café are very large.", "Các suất ăn ở quán này rất lớn."),
            ("procedure", "N", "quy trình, thủ tục", "Follow the safety procedure at all times.", "Luôn làm theo quy trình an toàn."),
            ("stock", "N", "hàng trong kho, hàng sẵn có", "We need to check the stock every week.", "Chúng ta cần kiểm tra hàng trong kho mỗi tuần."),
            ("delivery", "N", "việc giao hàng, đợt hàng giao", "The delivery arrives before breakfast.", "Hàng được giao đến trước bữa sáng."),
            ("straightforward", "A", "đơn giản, dễ hiểu, không rắc rối", "The instructions are straightforward.", "Các hướng dẫn rất đơn giản."),
        ]),
    ],
    "listening": [
        {"id": "L1", "title": "Working at Milo's Restaurants (Part 1, câu 1–10)",
         "instr": ("Nghe một nhân viên tuyển dụng nói chuyện với người đang tìm việc ở nhà hàng. Đọc ghi chú trước khi nghe, nghe lại bao nhiêu lần cũng được. "
                   "Trong đề thật bạn tự điền một từ hoặc một con số; ở đây chọn đáp án đúng trước, bài sau gõ lại. Âm thanh do app đọc lại lời thoại."),
         "turns": TURNS, "qs": QS},
    ],
    "my": [
        {"vi": "Viết 3–5 câu về công việc đầu tiên bạn muốn có: bạn muốn công ty cung cấp những phúc lợi nào và bạn sẽ làm gì để được nhận. Dùng ít nhất ba từ của bài (provide, vacancy, requirement, reference, employee, responsibility...) và ít nhất một câu với will.",
         "en": "Write 3–5 sentences about the first job you would like: what the company will provide and what you will do to get it.",
         "model": "Next year I am going to look for a vacancy at a hotel. I think the company will provide training for every new employee, and I will ask my teacher for a reference. My main responsibility will be to welcome guests, so good English is a requirement."},
    ],
}
