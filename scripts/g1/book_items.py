"""Book exercises of week 1, typed in from the scans with the books' answer keys and a Vietnamese reason for each answer.

The owner runs this app privately (the repository is private), so the exercises, keys and notes of the books are kept here
so the learner can work them in the app. Sources:
  B2  = Destination B2 Grammar & Vocabulary (Mann & Taylore-Knowles, Macmillan), Unit 1 pp. 6-11, key p. 229
  G65 = IELTS Grammar for Bands 6.5 and above (Hopkins & Cullen, Cambridge), Unit 1, section C, key p. 220

Line formats (fields split by " | "):
  choice : stem | right | wrong | wrong... | why     stem with "( )" is a cloze, otherwise it is a prompt shown as is
  typed  : text with ( ㉠ ) | accepted;accepted | tip
Each section is (day, code, source, title, instruction, kind, lines)."""
from __future__ import annotations

B2 = "Destination B2, Unit 1"
G65 = "IELTS Grammar 6.5+, Unit 1"
G3 = "IELTS Grammar 6.5+, Unit 3"
B18 = "Destination B2, Unit 18"
B3 = "Destination B2, Unit 3"

SECTIONS: list[tuple] = [
    # ---------------------------------------------------------------- day 1
    (1, "A", B2 + " · bài A (trang 8)", "Khoanh từ đúng", "Chọn cách nói đúng với ý của câu. Hỏi: người nói trình bày việc này như thói quen/sự thật, hay như việc đang diễn ra?", "choice", [
        "Elizabeth ( ) to bed at around eleven o'clock. | usually goes | is usually going | `usually` = thói quen lặp lại → hiện tại đơn. Ngôi thứ ba số ít nên có -s.",
        "Dan ( ) on the other phone right now. | is talking | talks | `right now` = đang xảy ra lúc nói → hiện tại tiếp diễn.",
        "We ( ) any meat at the moment as we're both on a diet. | aren't eating | don't eat | `at the moment` + đang ăn kiêng = tạm thời → tiếp diễn. Bình thường họ vẫn ăn thịt.",
        "( ) increasingly safe? | Is air travel getting | Does air travel get | `increasingly` nói về một xu hướng đang thay đổi → tiếp diễn (trục: situation changing).",
        "My mum ( ) me every weekend without fail. | calls | is calling | `every weekend without fail` = thói quen đều đặn → đơn.",
        "How much ( )? | do babysitters generally earn | are babysitters generally earning | `generally` nói về quy luật chung, không phải việc tạm thời → đơn. Câu hỏi mượn `do`.",
        "( ) up with excuses for not having done your homework. It's so annoying! | You're always coming | You always come | Câu có chữ `annoying`: `always` + tiếp diễn để phàn nàn việc lặp lại quá mức người nói thấy khó chịu.",
        "Chọn cặp đúng cho: «___ out much during the week but ___ to go out somewhere on Saturday night.» | I don't go / I always try | I'm not going / I'm always trying | Cả hai vế nói về thói quen chung nên dùng đơn. Không có ý phàn nàn nên không dùng `always` + tiếp diễn.",
        "No, the train ( ) at Cirencester on Saturdays. | does stop | is stopping | `on Saturdays` = lịch cố định; `does stop` nhấn mạnh để đính chính lại câu trước (xem thẻ nhấn mạnh với do/does).",
        "My mum ( ) part in ice-skating competitions almost every weekend. | takes | is taking | `almost every weekend` = thói quen → đơn. `take part in` là cụm cố định.",
    ]),
    (1, "B", B2 + " · bài B (trang 8)", "Sửa cho đúng (gõ lại)", "Câu gốc đang sai ở phần in đậm. Gõ phần thay thế đúng. Cách làm: hỏi trước 'người nói muốn nói gì?', rồi mới chọn thì.", "typed", [
        "My dad ( ㉠ ) late on Saturday mornings. | often gets up;usually gets up;frequently gets up | Thói quen → đơn. `often` đứng trước động từ chính, nên không đi với `is getting up`.",
        "( ㉠ ) any other languages apart from English? | Do you speak | Câu hỏi hiện tại đơn dùng `Do`. `speak` là động từ nguyên thể.",
        "( ㉠ ) all my Christmas presents and it's only October! | I've already bought;I have already bought | Việc xong, kết quả còn liên quan tới bây giờ, không nói mốc thời gian → hiện tại hoàn thành. `already` đứng giữa `have` và V3.",
        "It's the first time ( ㉠ ) a party at home. | I've ever had;I have ever had;I've had;I have had | Mẫu `It's the first time + have/has + V3`: luôn dùng hiện tại hoàn thành, không dùng `I'm having`.",
        "Actually, I think Darren ( ㉠ ) quite hard sometimes. | works;does work | `Actually` là đính chính nên có thể dùng `does work` để nhấn mạnh. Sau `does` là nguyên thể, không thêm -s (`does works` sai).",
        "Carlo ( ㉠ ) Chinese food before. | has never eaten;has not eaten;hasn't eaten | `before` = từ trước tới giờ → hiện tại hoàn thành, `never` đứng giữa `has` và V3.",
        "Sean ( ㉠ ) a table for tonight. | has already booked;has booked already;'s already booked | Việc đã xong, kết quả liên quan tối nay → hiện tại hoàn thành. Dùng `already`, không dùng đơn `already books`.",
        "( ㉠ ) any help painting her new flat? | Does Melanie need;Does she need | `need` là động từ trạng thái, không dùng tiếp diễn. Câu hỏi mượn `Does`, chủ ngữ ở sau.",
    ]),
    # ---------------------------------------------------------------- day 2
    (2, "G", B2 + " · bài G (trang 9)", "Nối để thành câu", "Mỗi vế đầu có hai dạng gần nhau (think/thinking, look/looking, have/having, be/being). Chọn vế sau khớp với nghĩa của động từ.", "choice", [
        "«I think ...» nối với phần nào? | I'm going to buy the new Racetrack CD. | of getting Dad a CD for his birthday. | darker hair than her sister. | like he needs a holiday! | `think` = ý kiến (trạng thái) → đơn: «I think I'm going to buy…». Phần `of getting` chỉ đi với `thinking of`.",
        "«I'm thinking ...» nối với phần nào? | of getting Dad a CD for his birthday. | I'm going to buy the new Racetrack CD. | not old enough to drive a car. | very annoying at the moment! | `thinking` = đang cân nhắc, ý nghĩ đang diễn ra → tiếp diễn, và `think of + V-ing`.",
        "«Phil's looking ...» nối với phần nào? | for his glasses. Have you seen them? | a haircut at the moment. | like he needs a holiday! | darker hair than her sister. | `look for` = đi tìm (hành động đang làm). Không nhầm với `look like` = trông như.",
        "«Phil looks ...» nối với phần nào? | like he needs a holiday! | for his glasses. Have you seen them? | darker hair than her sister. | not old enough to drive a car. | `looks like` = vẻ ngoài (trạng thái) → đơn.",
        "«Claire has ...» nối với phần nào? | darker hair than her sister. | a haircut at the moment. | like he needs a holiday! | of getting Dad a CD for his birthday. | `have` = sở hữu/đặc điểm (trạng thái) → không dùng tiếp diễn.",
        "«Claire is having ...» nối với phần nào? | a haircut at the moment. | darker hair than her sister. | for his glasses. Have you seen them? | like he needs a holiday! | `have a haircut` = trải nghiệm/hành động đang diễn ra → tiếp diễn được. Khác `has` = sở hữu.",
        "«Andy is ...» nối với phần nào? | not old enough to drive a car. | very annoying at the moment! | a haircut at the moment. | like he needs a holiday! | `is` + tính từ = trạng thái hiện tại bình thường (một sự thật về tuổi).",
        "«Andy is being ...» nối với phần nào? | very annoying at the moment! | not old enough to drive a car. | darker hair than her sister. | of getting Dad a CD for his birthday. | `be` ở tiếp diễn = cư xử như thế trong lúc này, chỉ tạm thời: `is being annoying` ≠ `is annoying` (tính cách).",
    ]),
    (2, "F", B2 + " · bài F (trang 10)", "Điền động từ: Ancient aviators?", "Đoạn văn về các đường vẽ ở sa mạc Nazca. Chín chỗ trống dùng các động từ be, disagree, do, include, know, look, see, seem, understand. Hỏi từng chỗ: đây là trạng thái hay hành động?", "typed", [
        "Everyone ( ㉠ ) that humans have been flying for only a few hundred years. | knows | `know` là động từ trạng thái. Chủ ngữ `Everyone` là ngôi thứ ba số ít nên có -s.",
        "But ( ㉠ ) it possible that ancient civilizations also had the ability and technology to fly? | is | Câu hỏi đảo: `Is it possible…?`. `be` ở đây là trạng thái.",
        "On the ground, they just ( ㉠ ) like straight lines. | look | `look like` = trông như (vẻ ngoài, trạng thái). Chủ ngữ `they` nên không có -s.",
        "But when you ( ㉠ ) them from the air, you understand exactly what they are. | see | `see` = nhìn thấy; sau `when` dùng hiện tại đơn.",
        "But when you see them from the air, you ( ㉠ ) exactly what they are. | understand;know;see | `understand` là động từ trạng thái (tư duy) → đơn. Sách chấp nhận cả `know` và `see`.",
        "The pictures ( ㉠ ) animals, birds and symbols. | include | `include` = bao gồm (quan hệ giữa các vật), động từ trạng thái → đơn.",
        "One bizarre theory, which most mainstream scientists ( ㉠ ) with, is that the people flew above the lines in balloons. | disagree | `disagree` = ý kiến, trạng thái. Chủ ngữ số nhiều nên không có -s.",
        "It ( ㉠ ) incredible, but a few people do believe it's possible. | seems | `seem` = vẻ ngoài, trạng thái. Chủ ngữ `It` nên có -s.",
        "It seems incredible, but a few people ( ㉠ ) believe it's possible. | do | Nhấn mạnh với `do`: trái với điều vừa nói («có vẻ khó tin, nhưng vài người vẫn tin»). Sau `do` là nguyên thể `believe`.",
    ]),
    (1, "C1", G65 + " · bài C1 (trang 4)", "Chọn vế sau đúng", "Hai vế sau khác nhau ở ý: một vế nói thói quen hoặc sự thật, một vế nói việc tạm thời hoặc đang xảy ra. Chọn vế khớp với động từ.", "choice", [
        "«Fiona is watching television ...» | because her favourite film star is on. | when she has time. | Tiếp diễn = đang xem lúc này, vì có lý do cụ thể. Vế `when she has time` đi với thói quen (đơn).",
        "«I'm having my lunch ...» | early today as I have an appointment. | at one o'clock every day. | Tiếp diễn = tạm thời, hôm nay khác thường. `every day` đi với đơn (`I have my lunch`).",
        "«I do the shopping ...» | at the same time every week. | today for a friend who's ill. | Đơn = thói quen cố định. Vế `today for a friend who's ill` cần `I'm doing`.",
        "«What are you doing ...» | to your sister? Leave her alone! | to your sister when she behaves badly? | Tiếp diễn = đang làm ngay bây giờ (`Leave her alone!`). Hỏi về thói quen phải là `What do you do…`.",
        "«I wear casual clothes ...» | at the weekend. | because we're having a party at lunchtime. | Đơn = thói quen. Vế sau với `because we're having a party` cần `I'm wearing` (tạm thời).",
        "«Teachers work hard ...» | but they get long holidays. | to get the concert ready for next week. | Đơn = sự thật chung về nghề giáo viên. Vế `to get the concert ready for next week` nói một việc tạm thời, cần `are working`.",
        "«The company's financial situation is improving ...» | now that it has a new Chief Executive. | when there is greater demand for its products. | Tiếp diễn = xu hướng đang thay đổi, `now that…` chỉ lý do mới xuất hiện. `when…` đi với sự thật chung.",
        "«Serge is thinking of retiring early ...» | because he isn't happy at work any more. | every time something bad happens at work. | `is thinking of` = đang cân nhắc, tạm thời. `every time…` đi với thói quen.",
    ]),
    (1, "C2", G65 + " · bài C2 (trang 4)", "Chia động từ trong ngoặc", "Gõ dạng đúng của động từ (có thể gồm cả trợ động từ). Với mỗi câu, hỏi: đây là thói quen/sự thật, hay việc tạm thời/đang làm?", "typed", [
        "My tutor ( ㉠ ) (see) me for a tutorial every Monday at two o'clock. | sees | `every Monday` = thói quen → đơn. Ngôi thứ ba nên có -s.",
        "John ( ㉠ ) (not/study) very hard at the moment. | isn't studying;is not studying | `at the moment` = tạm thời → tiếp diễn phủ định.",
        "John isn't studying very hard at the moment. I ( ㉠ ) (not/think) he'll pass his exams. | don't think;do not think | `think` ở nghĩa ý kiến là động từ trạng thái → đơn. Phủ định mượn `do`.",
        "'What ( ㉠ ) (he/do)?' 'He's trying to fix the television aerial.' | is he doing;'s he doing | Hỏi về việc đang xảy ra → tiếp diễn. Câu hỏi đảo `is he doing`.",
        "'What is he doing?' 'He ( ㉠ ) (try) to fix the television aerial.' | is trying;'s trying | Việc đang diễn ra lúc nói → tiếp diễn.",
        "Animals ( ㉠ ) (breathe in) oxygen and give out carbon dioxide. | breathe in | Sự thật khoa học → đơn. Chủ ngữ số nhiều nên không có -s.",
        "Animals breathe in oxygen and ( ㉠ ) (give out) carbon dioxide. | give out | Sự thật khoa học → đơn.",
        "Be quiet! I ( ㉠ ) (want) to hear the news. | want | `want` là động từ trạng thái → luôn đơn, kể cả khi việc đang xảy ra (không nói `am wanting`).",
        "In my country we ( ㉠ ) (drive) on the right-hand side of the road. | drive | Quy tắc cố định, sự thật chung → đơn.",
        "My friend Joe's parents ( ㉠ ) (travel) round the world this summer, and probably won't be back for a couple of months. | are travelling;are traveling;'re travelling;'re traveling | `this summer` + sẽ vắng lâu = tạm thời → tiếp diễn.",
        "The college ( ㉠ ) (run) the same course every year. | runs | `every year` = thói quen lặp lại → đơn. Chủ ngữ số ít nên có -s.",
        "Numbers of wild butterflies ( ㉠ ) (fall) as a result of changes in farming methods. | are falling | Xu hướng đang thay đổi → tiếp diễn. Dạng viết Task 1 quen dùng.",
    ]),
    (2, "C3", G65 + " · bài C3 (trang 5)", "Điền động từ trong khung: năng lượng", "Đoạn văn về năng lượng. Tám chỗ trống dùng agree, catch up, cause, have, go up, know, think, use. Chọn thì đúng cho từng chỗ.", "typed", [
        "We ( ㉠ ) energy for three main things: electricity production, heating and transport. | use | Sự thật chung → đơn. (Ví dụ của sách.)",
        "For the first two, we ( ㉠ ) options such as solar and wind power, or natural gas. | have | `have` = sở hữu (trạng thái) → đơn, không dùng `are having`.",
        "In China, domestic energy consumption ( ㉠ ) year by year. | is going up | `year by year` cho biết đây là thay đổi dần theo thời gian → tiếp diễn.",
        "In similar regions, demand ( ㉠ ) fast. | is catching up | Cũng là thay đổi đang diễn ra → tiếp diễn.",
        "We ( ㉠ ) how to use energy more efficiently now than in the past. | know | `know` là động từ trạng thái → đơn.",
        "The worldwide rise in demand and the rate of global warming ( ㉠ ) great concern amongst experts. | is causing | Hiện tượng đang diễn ra, ảnh hưởng ngay lúc này → tiếp diễn (dạng rút gọn `'s causing` cũng được).",
        "Some scientists ( ㉠ ) that the climate crisis is so serious that we are already too late to save the planet. | think | `think` = ý kiến → đơn.",
        "However, most experts ( ㉠ ) that it is essential to increase the use of renewable energy. | agree | `agree` là động từ trạng thái (tư duy) → đơn.",
    ]),
    # ---------------------------------------------------------------- day 3
    (3, "C", B2 + " · bài C (trang 8)", "Chia động từ: hiện tại hoàn thành", "Gõ dạng đúng. Hoàn thành đơn = đã xong/kết quả; hoàn thành tiếp diễn = làm liên tục đến giờ, nhấn vào quá trình.", "typed", [
        "It's the first time ( ㉠ ) (I / ever / eat) octopus! | I've ever eaten;I have ever eaten | Mẫu `It's the first time + have + V3`. `ever` đứng giữa `have` và V3.",
        "Sandy ( ㉠ ) (not / see) his sister since she went to university. | hasn't seen;has not seen | `since` + mốc quá khứ → hoàn thành. `see` là động từ trạng thái nên không dùng tiếp diễn.",
        "They ( ㉠ ) (go) on holiday to Spain and won't be back until the end of the month. | have gone;'ve gone | `have gone` = đã đi và đang ở đó. `have been` là đã đi và đã về. Câu có `won't be back` nên dùng `gone`.",
        "Poor Tracy! She ( ㉠ ) (write) that essay for hours now and she still hasn't finished! | has been writing;'s been writing | `for hours now` + chưa xong, nhấn vào quá trình → hoàn thành tiếp diễn.",
        "( ㉠ ) (you / ever / meet) anyone famous? | Have you ever met | Kinh nghiệm cho tới giờ, không nói thời điểm → hoàn thành đơn. Không dùng tiếp diễn với `ever`.",
        "( ㉠ ) (I / try) to get in touch with Jenny all morning but I can't find her anywhere. | I've been trying;I have been trying | `all morning` + cố liên tục, nhấn vào nỗ lực → hoàn thành tiếp diễn.",
        "( ㉠ ) (I / not finish) the book yet so I can't tell you what happens. | I haven't finished;I have not finished | `yet` đi với hoàn thành đơn. Chưa xong nên không dùng tiếp diễn.",
        "( ㉠ ) (you / already / decide) where you're going this summer? | Have you already decided | Kết quả của một quyết định, liên quan tới bây giờ → hoàn thành đơn. `already` đứng giữa.",
        "( ㉠ ) (We / live) here for the last six years. | We've lived;We have lived;We've been living;We have been living | `for the last six years` → cả hai dạng được. `live` là việc kéo dài nên gần như không khác nghĩa.",
        "( ㉠ ) (I / never / hear) such nonsense! | I've never heard;I have never heard | Kinh nghiệm cho tới giờ → hoàn thành đơn. `never` đứng giữa `have` và V3; không dùng tiếp diễn với `never`.",
    ]),
    (3, "U3C1", G3 + " · bài C1 (trang 23)", "Sửa thì: thư xin học ngành Zoology", "Trong lá thư xin học, những động từ sau bị dùng sai thì. Gõ dạng đúng (sách còn các câu đúng không cần sửa: have always been, have enjoyed, have read, have recently joined, have not spent).", "typed", [
        "As you ( ㉠ ) in Section A of this application, I have a good academic record. | have already seen | Kết quả từ trước còn liên quan tới bây giờ, không nói mốc thời gian → hoàn thành đơn, không dùng quá khứ đơn `already saw`.",
        "I ( ㉠ ) the results of my recent exams, all of which were excellent. | have just received | `just` + việc vừa xảy ra, liên quan bây giờ → hoàn thành đơn.",
        "I have just received the results of my recent exams, all of which ( ㉠ ) excellent. | were | Kết quả kỳ thi là sự việc đã xong ở quá khứ; mệnh đề này mô tả chúng lúc đó → quá khứ đơn.",
        "Last year I ( ㉠ ) my school at badminton. | represented | `Last year` là mốc thời gian đã qua → quá khứ đơn, không dùng hoàn thành.",
        "I ( ㉠ ) in football teams since I was eleven. | have played | `since` + mốc quá khứ, nay vẫn còn chơi → hoàn thành đơn.",
        "I ( ㉠ ) abroad much yet, although as a young child I went to Singapore and Hong Kong with my family. | have not travelled;haven't travelled;have not traveled;haven't traveled | `yet` → hoàn thành đơn phủ định.",
        "As a young child I ( ㉠ ) to Singapore and Hong Kong with my family. | went | `as a young child` là thời điểm đã qua → quá khứ đơn. Dùng `have been` là lỗi phổ biến.",
    ]),
    (3, "U3C3", G3 + " · bài C3 (trang 24)", "Chọn dạng đúng: email gửi thầy", "Email của sinh viên Sunita gửi thầy Paul. Với mỗi câu hỏi: có mốc thời gian đã qua không? Có kết quả liên quan bây giờ không? Có nhấn vào quá trình không?", "choice", [
        "( ) your message to us all about the seminar on Friday. | I've just received | I've just been receiving | `just` + việc vừa nhận xong, chỉ cần kết quả → hoàn thành đơn. Nhận một lần nên không dùng tiếp diễn.",
        "( ) on my presentation for the last week. | I've been working | I've worked | `for the last week` nhấn vào quá trình kéo dài → hoàn thành tiếp diễn.",
        "...and ( ) it, so I am happy to be one of the first to present. | have now finished | now finished | `now` + kết quả bây giờ (đã xong nên có thể trình bày) → hoàn thành đơn.",
        "However, ( ) an appointment to see the university careers advisor immediately after the seminar. | I've made | I made | Quan tâm kết quả bây giờ: cuộc hẹn đang có và ảnh hưởng đến lịch → hoàn thành đơn.",
        "At last week's lecture ( ) that we should use slides. | you said | you've said | `at last week's lecture` là mốc quá khứ → quá khứ đơn, không dùng hoàn thành.",
        "( ) my slides but I think I may have too many. | I have prepared | I prepared | Kết quả liên quan bây giờ: slide đã có và người nói đang băn khoăn về số lượng → hoàn thành đơn.",
        "( ) lots of presentations before, and I feel OK about this one. | I've done | I did | Kinh nghiệm cho đến bây giờ (`before` không nêu mốc cụ thể) → hoàn thành đơn.",
        "In my last presentation ( ) about forty slides. | I used | I have been using | `my last presentation` là một lần đã xong trong quá khứ → quá khứ đơn.",
        "( ) to Professor Russell's lecture yesterday. | I went | I've been | `yesterday` là mốc quá khứ xác định → quá khứ đơn, không dùng hoàn thành.",
        "...and ( ) quite a lot that is relevant to this course. | learnt | have been learning | Một việc đã xong cùng mốc `yesterday` → quá khứ đơn.",
        "( ) about this - maybe it is better to stick to the materials. | I've been wondering | I wondered | Cân nhắc kéo dài đến bây giờ, nhấn vào hoạt động → hoàn thành tiếp diễn.",
        "...to stick to the materials and references ( ) us. | you've given | you've been giving | Nhấn vào kết quả (tài liệu đã được đưa), không nhấn vào quá trình → hoàn thành đơn.",
    ]),
    (3, "U3C4", G3 + " · bài C4 (trang 25)", "Điền động từ: phỏng vấn sinh viên Nhật", "Cuộc phỏng vấn giữa người phỏng vấn và một sinh viên Nhật. Dùng hoàn thành đơn hoặc hoàn thành tiếp diễn. Sách đã làm mẫu câu 1: «How long have you been living here?».", "typed", [
        "I ( ㉠ ) (live) in London for the past three years. I come from Japan originally. | 've been living;have been living;'ve lived;have lived | `for the past three years` → cả hai dạng được; `live` kéo dài nên nghĩa gần như không khác.",
        "I ( ㉠ ) (study) at a college here since I arrived. | 've been studying;have been studying | Sách chọn tiếp diễn vì nhấn vào hoạt động học.",
        "( ㉠ ) (you / do) any travelling over the past three years? | Have you done | Câu hỏi về kết quả/kinh nghiệm → hoàn thành đơn.",
        "I ( ㉠ ) (be) really lucky. | 've been;have been | `be` là động từ trạng thái nên không dùng tiếp diễn.",
        "I have long holidays so I ( ㉠ ) (travel) all over Europe. | 've travelled;have travelled;'ve traveled;have traveled | Kinh nghiệm đã tích luỹ, không nêu số lần → hoàn thành đơn.",
        "What is the most interesting thing you ( ㉠ ) (do) recently? | 've done;have done | Hỏi kết quả → hoàn thành đơn.",
        "Well, I ( ㉠ ) (start) to play tennis. | 've started;have started | Việc mới bắt đầu, còn liên quan bây giờ → hoàn thành đơn.",
        "...and I ( ㉠ ) (have) singing lessons for a few months now too. | 've been having;have been having;'ve been taking;have been taking | `for a few months now` nhấn vào quá trình → hoàn thành tiếp diễn. `have` ở đây là `take lessons` (hành động) nên dùng tiếp diễn được.",
        "...the thing that I am most proud of is that I ( ㉠ ) (just / pass) my driving test. | 've just passed;have just passed | Việc vừa xong, kết quả liên quan bây giờ → hoàn thành đơn.",
        "It's the first time I ( ㉠ ) (take) it so I'm really pleased. | 've taken;have taken | Mẫu `It's the first time + have + V3`.",
        "...but I ( ㉠ ) (never / feel) so nervous in all my life! | 've never felt;have never felt;'ve never been;have never been | `never` + `in all my life` → hoàn thành đơn (cả `felt` và `been` được).",
        "I ( ㉠ ) (do) a Hospitality and Tourism course over here, so I need English for my studies and my job. | 've been doing;have been doing;'ve been taking;have been taking | Khoá học đang diễn ra, nhấn vào hoạt động → hoàn thành tiếp diễn.",
        "I ( ㉠ ) (always / want) to work in the tourist industry. | 've always wanted;have always wanted | `want` là động từ trạng thái → hoàn thành đơn, không dùng tiếp diễn.",
        "...because I ( ㉠ ) (always / be) interested in history and cultural sites. | 've always been;have always been | `be` là động từ trạng thái → hoàn thành đơn.",
        "...and I ( ㉠ ) (already / work) as a tour guide in my home town. | 've already worked;have already worked | `already` + kinh nghiệm đã có → hoàn thành đơn.",
    ]),
    (3, "U3C2", G3 + " · bài C2 (trang 22)", "Chọn thì theo biểu đồ: mua sắm trực tuyến", "Nhìn biểu đồ rồi chọn thì đúng. Hỏi: mốc thời gian đã kết thúc (quá khứ đơn) hay kéo dài tới bây giờ (hiện tại hoàn thành)?", "choice", [
        "The chart shows the percentage of British adults who ( ) online shopping since 2005. | have used | used | are using | `since 2005` = từ mốc đó đến bây giờ → hiện tại hoàn thành.",
        "The number of women who have shopped online ( ) by more than 60% since 2005. | has increased | increased | is increasing | `since 2005` → hoàn thành đơn: nhấn vào kết quả (đã tăng được bao nhiêu).",
        "The percentage of men who have shopped online ( ) to 60% in 2015. | rose | has risen | was rising | `in 2015` là mốc thời gian đã qua → quá khứ đơn.",
        "The number of women who have shopped online ( ) each year. | has risen | rose | rises | `each year` kéo dài đến bây giờ, biểu đồ có cả cột `present` → hoàn thành đơn.",
        "The percentage of men who shopped online ( ) greater than the percentage of women from 2005 to 2015. | was | has been | is | `from 2005 to 2015` là giai đoạn đã kết thúc → quá khứ đơn.",
        "However, British women ( ) British men in online shopping since 2015. | have caught up with | caught up with | catch up with | `since 2015` → hoàn thành đơn. (Số liệu biểu đồ: nữ vẫn thấp hơn nam một chút, nên là `caught up with`, không phải vượt qua.)",
        "The total number of people shopping online ( ) each year although the most significant rise occurred between 2005 and 2010. | has grown | grew | is growing | `each year` tới nay → hoàn thành đơn.",
        "The total number of people shopping online has grown each year although the most significant rise ( ) between 2005 and 2010. | occurred | has occurred | occurs | `between 2005 and 2010` là giai đoạn đã kết thúc → quá khứ đơn.",
    ]),
    (3, "D", B2 + " · bài D (trang 9)", "Điền từ trong khung: dấu hiệu của hoàn thành", "Mỗi chỗ trống một từ trong khung: already, before, ever, for, just, rarely, since, so, still, yet. Chú ý từ đứng ở đâu trong câu.", "typed", [
        "Have you ( ㉠ ) dreamt of winning the lottery? | ever | `ever` dùng trong câu hỏi về kinh nghiệm, đứng giữa chủ ngữ và V3.",
        "I haven't worked out how to set the timer on the video ( ㉠ ). | yet | `yet` ở cuối câu phủ định hoặc câu hỏi: đến giờ vẫn chưa.",
        "My dad's lived in the same house ( ㉠ ) he was born. | since | `since` + mốc thời gian hoặc một mệnh đề quá khứ.",
        "The film's only been on ( ㉠ ) a couple of minutes. | for | `for` + khoảng thời gian.",
        "Bruce has knocked three men out of the competition ( ㉠ ) far. | so | Cụm cố định `so far` = cho đến giờ.",
        "I ( ㉠ ) get the chance to get any exercise — I'm just too busy. | rarely | `rarely` là trạng từ tần suất của hiện tại đơn, đứng trước động từ chính.",
        "He's only ( ㉠ ) got home. | just | `just` = vừa mới, đứng giữa `has` và V3.",
        "It's eleven o'clock and Todd ( ㉠ ) hasn't come home. Where could he be? | still | `still` đứng trước `hasn't`: tới giờ vẫn chưa, người nói ngạc nhiên.",
        "I've never met Ruth ( ㉠ ). What's she like? | before | `before` ở cuối câu: trước giờ chưa gặp.",
        "Have you finished ( ㉠ )? That was quick! | already | `already` ở cuối câu hỏi diễn tả ngạc nhiên vì xong sớm.",
    ]),
    # ---------------------------------------------------------------- day 4
    (4, "E", B2 + " · bài E (trang 9)", "Chọn đáp án đúng (trộn bốn thì)", "Trộn cả bốn thì hiện tại. Trước khi chọn, hỏi: việc này là thói quen/sự thật, tạm thời, đã xong với kết quả bây giờ, hay làm liên tục đến giờ?", "choice", [
        "Ian ( ) a shower at the moment, so could you call back in about half an hour? | is taking | takes | has taken | has been taking | `at the moment` = đang xảy ra → tiếp diễn.",
        "( ) to Ipswich before? | Have you ever been | Do you ever go | Are you ever going | Have you ever been going | `before` + kinh nghiệm → hoàn thành đơn. Không dùng tiếp diễn với `ever`.",
        "I ( ) to all the local newspapers and TV stations to complain. | have already written | already write | already writing | have already been writing | Việc đã xong, kết quả liên quan bây giờ → hoàn thành đơn. `already` đứng giữa.",
        "( ) TV for the last four hours? Turn it off and get some exercise! | Have you been watching | Do you watch | Are you watching | Watched you | `for the last four hours` + phàn nàn về việc kéo dài → hoàn thành tiếp diễn.",
        "( ) hockey competitively or just for fun? | do you usually play | are you usually playing | have you usually played | have you usually been playing | `usually` = thói quen → hiện tại đơn.",
        "That's the first time ( ) an answer right today! | I have got | I get | I am getting | I have been getting | Mẫu `That's the first time + have + V3`.",
        "Jessica has ( ) left, I'm afraid. | already | yet | still | so far | `already` đứng giữa `has` và V3. `yet` ở cuối câu phủ định hoặc câu hỏi.",
        "Dan ( ) in the living room while we redecorate his bedroom. | is sleeping | sleeps | has slept | does sleep | `while we redecorate` = tạm thời → tiếp diễn.",
        "Unfortunately, Simone ( ) a day off very often. | doesn't get | isn't getting | hasn't got | hasn't been getting | `very often` = thói quen → đơn.",
        "Actually, I ( ) a cup of tea first thing every morning but then I switch to coffee. | do drink | am drinking | have drunk | have been drinking | `Actually` đính chính + `every morning`: `do drink` nhấn mạnh thói quen.",
    ]),
    (4, "H", B2 + " · bài H (trang 10)", "Tìm từ thừa: International friends", "Mỗi dòng của đoạn văn có đúng một từ thừa (chưa kể từ bị thừa ở dòng khác). Chọn từ thừa trong dòng được hỏi.", "choice", [
        "Dòng 1: «I've been to travelling round Europe all summer. It's the first time I've» | to | been | travelling | summer | Sửa: «I've been travelling round Europe all summer». `to` thừa.",
        "Dòng 2: «ever been going abroad, and I've had a fantastic time! I've seen» | going | ever | abroad | been | Sau `It's the first time I've ever been` là `abroad`: `been going` sai.",
        "Dòng 3: «loads of interesting places and I have to also made loads of new friends.» | to | also | made | loads | Sửa: «I have also made loads of new friends». `to` thừa.",
        "Dòng 4: «I've been decided to stay in touch with them now I'm back. One of» | been | decided | stay | now | Sửa: «I've decided to stay in touch». `been` thừa.",
        "Dòng 5: «them, Giselle, is French. She was making on holiday too. We now send» | making | French | holiday | now | Sửa: «She was on holiday too». `making` thừa.",
        "Dòng 6: «text messages are to each other all the time. They're usually in English» | are | text | each | usually | Sửa: «We now send text messages to each other». `are` thừa.",
        "Dòng 7: «because my French isn't very good! I'm planning to have visit her in» | have | planning | visit | good | Sửa: «I'm planning to visit her». `have` thừa.",
        "Dòng 8: «France next year sometime. I hope I can. I am love meeting people from» | am | hope | can | love | Sửa: «I love meeting people». `love` là động từ trạng thái, không đi với `am`.",
        "Dòng 9: «other countries! I want to have had lots of friends from all over the world!» | had | want | lots | friends | Sửa: «I want to have lots of friends». `had` thừa.",
        "Dòng 10: «Travelling certainly broadens the mind but it also is broadens your circle of» | is | also | broadens | circle | Sửa: «it also broadens your circle of friends». `is` thừa.",
    ]),
    (4, "I", B2 + " · bài I (trang 11)", "Mỗi chỗ trống một từ: Holiday Blues", "Đoạn hội thoại giữa Sheila, Matt và Alison trong lúc chờ tàu. Gõ một từ cho mỗi chỗ trống.", "typed", [
        "'You've ( ㉠ ) looking at that timetable for the last ten minutes. It can't be that confusing!' said Sheila angrily. | been | `have been looking` = hoàn thành tiếp diễn: nhìn liên tục mười phút nay.",
        "'I ( ㉠ ) wish you'd be quiet! I've got a splitting headache thanks to you!' replied Matt. | do;really | Nhấn mạnh cảm xúc: `I do wish` hoặc `I really wish`.",
        "'I do wish you'd be quiet! I've ( ㉠ ) a splitting headache thanks to you!' | got | `I've got` = đang có (sở hữu/trạng thái), dùng nhiều trong tiếng Anh Anh.",
        "'Mum! Dad! Please!' said Alison. 'You're both ( ㉠ ) very silly.' | being | `be` ở tiếp diễn = cư xử như thế lúc này, chỉ tạm thời.",
        "( ㉠ ) is no point at all in blaming each other. | There | Cấu trúc `There is no point in + V-ing`.",
        "'You ( ㉠ ) quite right, darling. I am sorry,' said Sheila. | are | `be` ở hiện tại đơn, ngôi `you`.",
        "'You are quite right, darling. I ( ㉠ ) sorry,' said Sheila. | am;'m | `be` ở hiện tại đơn, ngôi `I`.",
        "Well, it ( ㉠ ) like we have definitely missed the last train today. | looks;seems | `look/seem like` = trông như; động từ trạng thái nên chia đơn.",
        "Well, it looks like we ( ㉠ ) definitely missed the last train today. | have | Hoàn thành đơn: bây giờ đã lỡ tàu cuối. `definitely` đứng giữa `have` và V3.",
        "'I ( ㉠ ) so,' said Sheila. 'I mean, it did leave at 18.20.' | think | `think` = ý kiến → đơn. Câu trả lời ngắn: `I think so`.",
        "'Well, one thing is ( ㉠ ) in doubt,' said Matt. | not | Cụm `not in doubt` = chắc chắn.",
        "'This is the worst holiday we've ( ㉠ ) been on,' said Matt. | ever | Mẫu `the worst/best… + have ever + V3`.",
    ]),
    (4, "J", B2 + " · bài J (trang 11)", "Viết lại câu với từ cho sẵn", "Điền từ hai đến năm chữ để câu thứ hai có nghĩa như câu thứ nhất, bắt buộc dùng từ cho sẵn (viết hoa trong ngoặc ở đề bài).", "typed", [
        "What's the price of the tickets, Jimmy? (từ cho sẵn: much) → How ( ㉠ ), Jimmy? | much do the tickets cost;much are the tickets | Hỏi giá: `How much do the tickets cost?` hoặc `How much are the tickets?`.",
        "Are these your trainers? (từ cho sẵn: to) → Do ( ㉠ ) you? | these trainers belong to | `belong to` là động từ trạng thái, chỉ chia đơn.",
        "Sasha's not keen on team sports at all. (từ cho sẵn: like) → Sasha ( ㉠ ) team sports at all. | does not like;doesn't like | `not keen on` = không thích → `doesn't like`.",
        "It's only her second time in a recording studio. (từ cho sẵn: been) → She ( ㉠ ) in a recording studio once before. | has only been | Mẫu `It's the second time` ↔ `has only been … once before`.",
        "We got here three hours ago. (từ cho sẵn: have) → We ( ㉠ ) three hours. | have been here for;have been here | Đã đến cách đây ba giờ và vẫn ở đây → hoàn thành đơn với `for` + khoảng thời gian.",
        "I started writing this two hours ago and it's still not right. (từ cho sẵn: writing) → I ( ㉠ ) hours and it's still not right. | have been writing this for | Làm liên tục đến giờ, nhấn vào quá trình → hoàn thành tiếp diễn.",
        "This is my first experience of flying alone. (từ cho sẵn: time) → It is the first ( ㉠ ) alone. | time I have flown;time I've flown | Mẫu `It's the first time + have + V3`.",
        "Sharon's in the bath at the moment. (từ cho sẵn: a) → Sharon ( ㉠ ) at the moment. | is having a bath | `have a bath` = hành động đang diễn ra → tiếp diễn.",
        "Paul enjoys surprises apart from on his birthday. (từ cho sẵn: does) → Paul ( ㉠ ) surprises, just not on his birthday! | does enjoy | Nhấn mạnh với `does` + nguyên thể.",
    ]),
    (4, "U1C4a", G65 + " · bài C4 (trang 5), biểu đồ trên", "Đọc biểu đồ: số nhân viên", "Nhìn biểu đồ rồi chọn dạng động từ đúng cho câu mô tả. Biểu đồ cho thấy một xu hướng thay đổi theo từng năm.", "choice", [
        "From the graphs, we can see that the number of employees employed by this firm ( ) each year. | is increasing | increases | has increased | is increased | Số nhân viên tăng đều qua năm 1–5: xu hướng đang thay đổi → tiếp diễn.",
    ]),
    (4, "U1C4b", G65 + " · bài C4 (trang 5), biểu đồ dưới", "Đọc biểu đồ: số nhân viên nghỉ việc", "Nhìn biểu đồ rồi chọn dạng động từ đúng cho câu mô tả.", "choice", [
        "...and the number of employees leaving after less than five years ( ). | is decreasing | decreases | has decreased | is decreased | Số người nghỉ việc giảm đều qua năm 1–5: xu hướng đang thay đổi → tiếp diễn.",
    ]),
    (4, "C4", G65 + " · bài C4 (trang 5)", "Tìm động từ sai: biểu đồ và quy trình", "Hai đoạn trích có sáu động từ sai (một câu đã làm mẫu: «we are seeing» → «we can see»). Ba câu về biểu đồ nằm ở bài riêng ngay trước đó.", "typed", [
        "The sun heats the ground. This ( ㉠ ) the air nearby and the warm air rises into the sky. | warms | Quy trình tự nhiên, sự thật chung → đơn. Mô tả quy trình thì dùng đơn cả đoạn.",
        "As the air ( ㉠ ), it becomes cooler and the water vapour inside it changes into droplets of water. | rises | Quy trình tự nhiên → đơn, không dùng `is rising`.",
        "...it becomes cooler and the water vapour inside it ( ㉠ ) into droplets of water. | changes | Chủ ngữ `the water vapour` số ít nên cần -s (lỗi hoà hợp chủ vị).",
    ]),
    # ---------------------------------------------------------------- day 5 (Destination B2 Unit 18: Education and learning)
    (5, "A18", B18 + " · bài A (trang 113)", "Điền từ trong khung: trường học", "Mỗi chỗ trống một từ trong khung của nhóm câu (prefect/pupil/student; achieve/reach; teach/learn; high/primary/secondary; degree/certificate/results). Chia dạng đúng (số nhiều, quá khứ…).", "typed", [
        "In our school, most classes have about 35 ( ㉠ ) in them. | pupils | `pupil` = học sinh ở trường (nhỏ tuổi); số nhiều nên thêm -s. `student` thường là sinh viên đại học.",
        "Every year, two new ( ㉠ ) are chosen from the best students in each class. | prefects | `prefect` = học sinh được chọn giúp giữ kỷ luật (trường kiểu Anh).",
        "The university accepts around 2000 new ( ㉠ ) every year. | students | Ở đại học dùng `students`.",
        "When he finally graduated, Victor felt he had ( ㉠ ) everything he set out to do. | achieved | `achieve` = đạt được mục tiêu. Quá khứ phân từ đi sau `had`.",
        "The work we're doing now will make more sense when you ( ㉠ ) the sixth form. | reach | `reach` = đến một giai đoạn. Sau `when` dùng hiện tại đơn cho tương lai.",
        "Who ( ㉠ ) you how to play the drums like that? | taught | `teach` = dạy (người khác); quá khứ bất quy tắc `taught`.",
        "I would love to ( ㉠ ) a new language I don't know anything about, like Swedish. | learn | `learn` = tự học. `teach` là dạy.",
        "Children in England go to ( ㉠ ) school from the ages of five to eleven. | primary | `primary school` = tiểu học (5–11 tuổi).",
        "In Britain, grammar schools, public schools and comprehensives are often referred to as ( ㉠ ) schools. | secondary | `secondary school` = trung học (từ 11 tuổi).",
        "Americans usually refer to their secondary school as a ( ㉠ ) school, and there are often separate junior and senior schools. | high | Ở Mỹ nói `high school`.",
        "The exam ( ㉠ ) come out today and I'm really nervous. I hope I've passed. | results | `exam results` = kết quả thi; `come out` = được công bố.",
        "I was so proud when my exam ( ㉠ ) finally arrived in the post. | certificate | `certificate` = chứng chỉ (giấy), khác `degree` = bằng đại học.",
        "I would prefer to go to university and do a ( ㉠ ) in astronomy, rather than start work. | degree | `do a degree in …` = học lấy bằng ngành nào.",
    ]),
    (5, "B18", B18 + " · bài B (trang 113)", "Khoanh từ đúng: các cặp dễ nhầm", "Mỗi câu có hai từ gần nghĩa. Chọn từ đúng với ngữ cảnh. Ghi lại lý do để nhớ cặp này.", "choice", [
        "I made a few mistakes in the exam and I don't think I ( ) it. | passed | took | `pass` = đỗ; `take` = đi thi (chưa biết kết quả). Ở đây nói về kết quả nên chọn `passed`.",
        "It's not always easy to ( ) how intelligent someone is. | measure | count | `measure` dùng cho thứ đo bằng mức độ (trí thông minh); `count` là đếm từng cái.",
        "Did you know that our French teacher can ( ) four languages? | speak | talk | `speak a language`; `talk` không đi trực tiếp với tên ngôn ngữ.",
        "My ( ) include a degree and an MA in chemistry. | qualifications | qualities | `qualifications` = bằng cấp; `qualities` = phẩm chất.",
        "Our headteacher had had her hair cut and I didn't ( ) her at first. | recognise | know | `recognise` = nhận ra ai/cái gì; `know` = biết (đã quen).",
        "In design and technology, we were given the ( ) of designing a stadium. | task | effort | `task` = nhiệm vụ được giao; `effort` = sự cố gắng.",
        "You'll find plenty of books on the ( ) of business studies in the library. | subject | lesson | `subject` = môn/chủ đề; `lesson` = buổi học.",
        "You have to ( ) hard in order to do well at university. | study | read | `study hard` = học chăm. `read hard` không có nghĩa này.",
        "Look at what we did in today's lesson and we'll have a quick ( ) tomorrow morning. | test | exam | `test` = bài kiểm tra ngắn; `exam` = kỳ thi lớn, thường trang trọng và dài hơn.",
        "Our teacher asked us to choose one of our ( ) to be our partner for the next exercise. | classmates | colleagues | `classmates` = bạn cùng lớp; `colleagues` = đồng nghiệp.",
    ]),
    (5, "C18", B18 + " · bài C (trang 113)", "Cụm động từ: một từ mỗi chỗ trống", "Điền một từ (giới từ hoặc trạng từ) để hoàn thành cụm động từ về học tập.", "typed", [
        "Just get ( ㉠ ) with Exercise C and I'll be back in a minute. | on | `get on with` = tiếp tục làm việc gì.",
        "My teacher says that I should sail ( ㉠ ) the exam, but I'm not so sure. | through | `sail through` = vượt qua rất dễ dàng.",
        "Dave didn't understand what Miss Smith was getting ( ㉠ ), so he asked her to explain it again. | at | `get at` = cố diễn đạt/ám chỉ điều gì.",
        "We all tried to convince our teacher to change his mind about the school trip and he finally came ( ㉠ ). | round;around | `come round` = bị thuyết phục đổi ý.",
        "If you make a mistake, just cross it ( ㉠ ) with a single line. | out;through | `cross out` = gạch bỏ.",
        "Belinda missed a few months of school because of illness and found it difficult to keep ( ㉠ ) with her classmates. | up | `keep up with` = theo kịp.",
        "The other kids were making fun of me, but I didn't catch ( ㉠ ) until I heard them laughing. | on | `catch on` = hiểu ra.",
    ]),
    (5, "D18", B18 + " · bài D (trang 114)", "Viết lại câu với từ cho sẵn", "Điền hai đến năm từ để câu thứ hai có nghĩa như câu thứ nhất, bắt buộc dùng từ cho sẵn.", "typed", [
        "The ideas in your essay need to be organised better. (từ cho sẵn: set) → You need to ( ㉠ ) in your essay better. | set out the ideas | `set out` = trình bày/sắp xếp rõ ràng.",
        "Why don't you consider the college's offer for a few days and then call them? (từ cho sẵn: over) → Why don't you ( ㉠ ) for a few days and then call them? | think the college's offer over | `think over` = cân nhắc; tân ngữ danh từ đứng giữa hoặc sau: `think the offer over`.",
        "You'll never pass the exam if you just stop trying like that. (từ cho sẵn: in) → You'll never pass the exam if you just ( ㉠ ) like that. | give in | `give in` = bỏ cuộc, ngừng cố gắng.",
        "When he was at university, Nick just couldn't handle all the work. (từ cho sẵn: deal) → Nick just couldn't ( ㉠ ) at university. | deal with all the work | `deal with` = xử lý, đối phó.",
        "I suddenly realised that I had left my homework at home. (từ cho sẵn: dawned) → ( ㉠ ) that I had left my homework at home. | suddenly dawned on me | `dawn on somebody` = ai đó chợt nhận ra.",
        "Ed was very lonely at university and he left after only one month. (từ cho sẵn: out) → ( ㉠ ) after only one month because he was very lonely. | dropped out of university | `drop out of` = bỏ dở khoá học.",
    ]),
    # ---------------------------------------------------------------- day 6
    (6, "E18", B18 + " · bài E (trang 114)", "Chọn đáp án đúng: cụm và kết hợp từ", "Chọn từ đi đúng với danh từ/cụm trong câu. Đây là các kết hợp từ (collocation): phải học cả cụm, không dịch từng chữ.", "choice", [
        "If you need to ( ) the teacher's attention, just put your hand up. | attract | pull | capture | draw | Theo đáp án của sách chọn `attract`. Nhớ cả hai cụm `attract attention` và `draw attention to`, không dùng `pull attention`.",
        "Make sure you ( ) your homework before you go out. | do | make | solve | write | `do your homework`.",
        "Could I ( ) a suggestion? Why not have piano lessons? | make | have | do | put | `make a suggestion`.",
        "I really don't ( ) the point of taking the exam when you're not ready for it. | see | take | have | mind | `see the point of …`.",
        "I'll meet you at the school gates during the lunch ( ). | break | gap | interval | pause | `lunch break`.",
        "Do you think you could pass that book ( ) to me, please? | over | under | through | in | `pass something over to somebody`.",
        "Mrs Dawson said that we are ( ) our lesson in the library next Monday. | having | making | reading | going | `have a lesson` (tiếp diễn cho kế hoạch đã xếp lịch).",
        "In English yesterday, we had a discussion ( ) different cultures. | about | around | for | from | `have a discussion about …`.",
        "( ) my opinion, maths shouldn't be a compulsory subject. | In | From | To | At | `in my opinion`.",
        "When you ( ) the exam tomorrow, try to stay calm and relaxed. | take | make | write | answer | `take an exam` = đi thi.",
        "My dad wants me to go to university, but I'm in ( ) minds about it. | two | my | some | different | `be in two minds about …` = còn phân vân.",
        "I still have a lot ( ) about the English language. | to learn | learning | for learning | of learning | `have a lot to learn about …`.",
        "If the examiner can't ( ) sense of your writing, you'll get a low mark. | make | bring | take | understand | `make sense of …` = hiểu được.",
        "I hadn't studied, so when the teacher asked me I had ( ) idea. | no | none | even | not | `have no idea` = không biết gì.",
    ]),
    (6, "F18", B18 + " · bài F (trang 115)", "Giới từ đi với động từ và tính từ", "Mỗi câu có một giới từ sai. Gõ giới từ đúng.", "typed", [
        "I've always admired our music teacher ( ㉠ ) being so patient. | for | `admire somebody for …`.",
        "My new school is quite similar ( ㉠ ) my old one. | to | `similar to …`.",
        "Mr Wilkins congratulated me ( ㉠ ) passing the exam. | on | `congratulate somebody on …`.",
        "I'd better go home and study ( ㉠ ) tomorrow's test. | for | `study for a test`.",
        "Ian is capable ( ㉠ ) doing very well this year if he works hard. | of | `be capable of doing …`.",
        "This course is suitable ( ㉠ ) students who are considering a career in the media. | for | `suitable for …`.",
        "If you don't get into university, you'll have to settle ( ㉠ ) art college. | for | `settle for …` = chấp nhận thứ kém hơn.",
        "After six attempts, Bill finally succeeded ( ㉠ ) passing his driving test. | in | `succeed in doing …`.",
    ]),
    (6, "G18", B18 + " · bài G (trang 115)", "Nhật ký bị nhoè chữ: điền từ gốc", "Một đoạn nhật ký bị nước làm nhoè các giới từ và từ nối. Gõ từ còn thiếu.", "typed", [
        "Well, my first day at the new school is over. I was able ( ㉠ ) make a few friends. | to | `be able to + nguyên thể`.",
        "...although I hope ( ㉠ ) I meet more people tomorrow. | that | `hope (that) + mệnh đề`.",
        "I met one girl I didn't like, who just boasted ( ㉠ ) her exam results. | about;of | `boast about/of …` = khoe khoang.",
        "...and succeeded ( ㉠ ) annoying everyone. | in | `succeed in doing …`.",
        "The teacher asked me what I'd been learning ( ㉠ ) at my other school. | about | `learn about …`.",
        "...and when I told her she said she failed ( ㉠ ) see how I would be able to catch up with the others. | to | `fail to do …`.",
        "I'm just as capable ( ㉠ ) doing the work as the others. | of | `be capable of doing …`.",
        "I'm really going to study hard ( ㉠ ) the test. | for | `study for a test`.",
    ]),
    (6, "H18", B18 + " · bài H (trang 115)", "Biến đổi từ (câu rời)", "Đổi dạng từ trong ngoặc để câu đúng. Chú ý số nhiều và loại từ cần điền.", "typed", [
        "I wonder if you could tell me who was awarded the ( ㉠ ) (SCHOLAR)? | scholarship | Sau `the` cần danh từ: `scholarship` = học bổng.",
        "Do you think that you pay enough ( ㉠ ) (ATTEND) in class? | attention | `pay attention` = chú ý. Phân biệt `attendance` = việc có mặt.",
        "Could you tell me what the ( ㉠ ) (SOLVE) to number seven is? | solution | `solution to …` = lời giải của vấn đề.",
        "My dad said I'd better spend more time on my ( ㉠ ) (STUDY). | studies | `my studies` luôn ở số nhiều khi nói việc học của mình.",
        "I would like to know what qualifications ( ㉠ ) (TEACH) require in your country. | teachers | Chủ ngữ số nhiều chỉ người → `teachers`.",
        "Joshua was suspended from school for a week for ( ㉠ ) (BEHAVE). | behaviour;behavior | Danh từ của `behave` là `behaviour` (Anh) / `behavior` (Mỹ).",
        "I did six hours of ( ㉠ ) (REVISE) for the test, and I still failed! | revision | `revision` = việc ôn tập (Anh).",
        "Please send photocopies of all your ( ㉠ ) (CERTIFY) to us at the address below. | certificates | `all your …` cần danh từ số nhiều: `certificates`.",
    ]),
    (6, "I18", B18 + " · bài I (trang 115)", "Biến đổi từ trong đoạn văn: Being unable to read", "Đổi dạng từ trong ngoặc. Với mỗi chỗ, tự hỏi trước: chỗ này cần danh từ, tính từ, trạng từ hay động từ?", "typed", [
        "It seems ( ㉠ ) (THINK) today not to provide children with a decent education. | unthinkable | `It seems + tính từ`: cần tính từ phủ định `unthinkable` = không thể tưởng tượng nổi.",
        "...not to provide children with a decent ( ㉠ ) (EDUCATE). | education | Sau `decent` cần danh từ.",
        "There is such an emphasis on ( ㉠ ) (ACADEMY) achievement these days. | academic | Trước danh từ `achievement` cần tính từ.",
        "...it's easy to forget what a problem ( ㉠ ) (LITERATE) used to be. | illiteracy | Danh từ phủ định: `illiteracy` = nạn mù chữ.",
        "Being unable to read can be ( ㉠ ) (INTENSE) embarrassing. | intensely | Trạng từ bổ nghĩa cho tính từ `embarrassing`.",
        "...and can make someone feel like a complete ( ㉠ ) (FAIL). | failure | Sau `a complete` cần danh từ: `failure`.",
        "Someone who can't read is often ( ㉠ ) (UNDERSTAND) afraid of certain situations. | understandably | Trạng từ: `understandably afraid` = đáng thông cảm khi sợ.",
        "The problem can seem ( ㉠ ) (SOLVE). | unsolvable | Tính từ phủ định sau `seem`.",
        "...and a ( ㉠ ) (REASON) amount of time, anyone can learn. | reasonable | Trước danh từ `amount` cần tính từ.",
        "Being able to read can lead to an ( ㉠ ) (IMPROVE) quality of life. | improved | Tính từ V3 trước danh từ `quality`.",
    ]),
    # ---------------------------------------------------------------- week 2, day 2 (build day 22): Destination B2 Unit 3, A and B
    # Answers: the book's key; reasons and the "outside the exam" notes follow the course's session 3 (stage 4: A, stage 5: B).
    (22, "W2A", B3 + " · bài A (trang 20)", "Quá khứ đơn hay quá khứ tiếp diễn", "Chọn đáp án của bài thi. Hỏi: người nói kể một việc đã xảy ra (một điểm), hay nhìn vào một khoảng tạm thời đang diễn ra?", "choice", [
        "I ( ) Maria for the first time at Ray's birthday party. | saw | was seeing | Kể một sự kiện đã xảy ra lần đầu → đáp án bài thi `saw`. Ngoài đời chỉ nói was seeing khi cố ý nhấn khoảnh khắc đang nhìn thấy; và `was seeing someone` còn hay được hiểu là đang hẹn hò.",
        "Richard ( ) TV when the phone rang. | was watching | watched | Chuông reo là việc ngắn cắt ngang; lúc đó việc xem TV đang diễn ra → `was watching`. Chia cả hai vế quá khứ đơn thì câu không cho biết hai việc diễn ra cùng lúc.",
        "When we were on holiday, we ( ) to the café almost every day. | went | were going | Nếu câu dừng ở `to the café`, cả hai đều được. Nhưng có `almost every day`: việc lặp lại, không còn tính tạm thời → đáp án bài thi `went`.",
        "Denise ( ) the song every day until she could sing it perfectly. | practised | was practising | `every day`: luyện lặp lại hằng ngày cho tới khi hát được → đáp án bài thi `practised`.",
        "The phone was engaged when I called. Who ( ) to? | were you talking | did you talk | Máy bận đúng lúc tôi gọi: việc đang nói chuyện là một khoảng tạm thời quanh mốc `when I called` → `were you talking`. Đây là đáp án bài thi; ngoài đời, hỏi gọn `Who did you talk to?` vẫn được hiểu.",
        "Mr Connors ( ) two houses and a villa in the south of France. | owned | was owning | `own` là động từ trạng thái: sở hữu nhà cửa là trạng thái ổn định, không ai sở hữu tạm thời vài hôm → `owned`. Nói was owning nghe như sắp mất nhà: câu đùa này giúp nhớ.",
        "I ( ) my homework as soon as I got home from school. | did | was doing | `as soon as I got home`: các việc nối tiếp nhau → đáp án bài thi `did`. Ngoài đời, `was doing` chỉ dùng khi muốn nhấn khoảng thời gian đang ngồi làm bài.",
        "A car came round the corner and I ( ) out of the way. | jumped | was jumping | Nhảy tránh xe là việc chớp nhoáng, nối tiếp `came` → `jumped`. Từng có người chọn was jumping để tả nửa giây lơ lửng trên không, nhưng không ai nhấn khoảng nửa giây ấy.",
        "When my dad met my mum, he ( ) as a bus driver. | was working | worked | Lúc bố gặp mẹ, công việc lái xe buýt là một giai đoạn tạm thời → đáp án bài thi `was working`. Ngoài đời, `worked` để nêu nghề của bố lúc đó cũng đúng.",
        "I ( ) up at six o'clock every morning last week! | got | was getting | `every morning last week`: việc lặp lại → đáp án bài thi `got`.",
        "My cousin and I ( ) on the computer when there was a power cut. | were playing | played | Mất điện bất ngờ cắt ngang lúc hai người đang chơi máy tính → `were playing`.",
        "No, that's not right. I ( ) the test. I got a B. | did pass | was passing | Cãi lại, nhấn mạnh: `did` + động từ nguyên thể. `was passing` không có nghĩa ở đây.",
    ]),
    (22, "W2B", B3 + " · bài B (trang 20)", "Chia động từ trong ngoặc", "Gõ dạng đúng của động từ trong ngoặc. Hỏi trước: một điểm hay một khoảng tạm thời? Có lặp lại không? Không thấy tính tạm thời thì chọn quá khứ đơn.", "typed", [
        "Where ( ㉠ ) (you / go) when I saw you on the bus last night? | were you going | Hình dung chiếc xe buýt chạy vụt qua: lúc tôi nhìn thấy, bạn đang trên đường đi đâu đó → `were you going`.",
        "( ㉠ ) (you / enjoy) the film? | Did you enjoy | Hỏi cảm nhận về bộ phim đã xem xong: người hỏi dùng thì đơn giản nhất, quá khứ đơn.",
        "When we shared a room, Zoe ( ㉠ ) (always / take) my things. It was so annoying! | was always taking | Than phiền về một thói quen trong quá khứ, có lời bình `It was so annoying!` → `was always taking`.",
        "When I went to get the tickets, I realised I ( ㉠ ) (not / have) any money. | didn't have;did not have | `have` (có tiền) là động từ trạng thái → quá khứ đơn, phủ định `didn't have`.",
        "When I was young, we ( ㉠ ) (go) to France every year on holiday. | went | `every year on holiday`: việc lặp lại hằng năm → đáp án bài thi `went`. Ngoài đời, người nói coi tuổi thơ là một giai đoạn tạm thời thì nói were going người nghe vẫn hiểu, nhưng bài thi chỉ chấp nhận went.",
        "Elvis ( ㉠ ) (become) famous for the song Blue Suede Shoes. | became | Một sự kiện trong đời một người đã khép lại → quá khứ đơn. become → became.",
        "When you rang last night, I ( ㉠ ) (work) in the garden so I didn't hear the phone. | was working | Chuông chỉ reo khoảng nửa phút; trong khoảng tạm thời đó tôi đang làm vườn nên không nghe thấy → `was working`. Ngôi I đi với was; sau didn't đọc hear, không đọc heard.",
        "I ( ㉠ ) (hear) from Davina last night. She says hello. | heard | Kể lại việc tối qua nhận được tin của Davina → quá khứ đơn. hear → heard.",
        "The old man ( ㉠ ) (appear) to be very tired and he slowly sat down. | appeared | `appear` (trông có vẻ) là trạng thái, nối với việc tiếp theo `sat down` → quá khứ đơn.",
        "We ( ㉠ ) (throw) a surprise party for my brother last Saturday. | threw | Bữa tiệc thứ Bảy tuần trước được kể như một sự kiện đã xong → đáp án bài thi `threw`. Chỉ khi muốn nhấn khoảng thời gian bữa tiệc đang diễn ra mới nói were throwing. throw là động từ bất quy tắc.",
    ]),
    # ---------------------------------------------------------------- week 2, day 3 (build day 23): Destination B2 Unit 3, C and D
    # Answers: the book's key; reasons follow the course's session 3 (stage 5: C, stage 6: D).
    (23, "W3C", B3 + " · bài C (trang 20)", "Lá thư của Charlotte", "Chọn đáp án đúng cho từng chỗ trống. Đọc trọn cả câu, cả câu trước và câu sau, rồi hỏi: việc này có xảy ra trước một việc quá khứ khác không? Không thì dùng quá khứ đơn.", "choice", [
        "I ( ) for school when I saw the postman and he (gave / had given) it to me. | had just left | just left | Rời nhà đi học xảy ra trước lúc nhìn thấy bác đưa thư (`saw`) → đáp án bài thi `had just left`. Văn nói đôi khi dùng just left.",
        "I had just left for school when I saw the postman and he ( ) it to me. | gave | had given | Bác đưa thư trao thư ngay lúc gặp: việc nối tiếp → quá khứ đơn.",
        "It was really funny! I ( ) it during maths and it (made / had made) me laugh. | read | had read | Kể tiếp: đọc thư trong giờ Toán → quá khứ đơn. read ở quá khứ đọc /red/.",
        "I read it during maths and it ( ) me laugh. | made | had made | Chuỗi việc nối tiếp → quá khứ đơn.",
        "I almost ( ) in trouble! | got | had got | Kể tiếp một việc → quá khứ đơn.",
        "Anyway, I'm excited because I ( ) my first judo lesson yesterday. | had | had had | Việc này xảy ra trước việc quá khứ nào? Không có: chỉ có `yesterday` và vế hiện tại `I'm excited` → quá khứ đơn `had`.",
        "I ( ) late for the lesson because when I (got / had got) there, I suddenly realised I (left / had left) my judo suit at home! | was | had been | Bị muộn là kết quả được kể lại → `was`. Đọc trọn câu: nguyên nhân xảy ra trước mới chia had + V3.",
        "I was late for the lesson because when I ( ) there, I suddenly realised I (left / had left) my judo suit at home! | got | had got | Lúc đến nơi là mốc → quá khứ đơn.",
        "I was late for the lesson because when I got there, I suddenly realised I ( ) my judo suit at home! | had left | left | Để quên bộ đồ xảy ra trước lúc đến nơi và nhận ra → đáp án bài thi `had left`. Văn nói đôi khi dùng left.",
        "So I ( ) all the way home and when I (got / had got) back, the lesson (already began / had already begun). | went | had gone | Phát hiện quên đồ rồi mới về nhà lấy: việc tiếp theo → quá khứ đơn.",
        "So I went all the way home and when I ( ) back, the lesson (already began / had already begun). | got | had got | Lúc quay lại là mốc → quá khứ đơn.",
        "So I went all the way home and when I got back, the lesson ( ). | had already begun | already began | Buổi học bắt đầu trước lúc tôi quay lại → `had already begun`. Đọc rõ had, không đọc thành has.",
        "The instructor was really nice, though, and I ( ) how to do some basic throws. | learned | had learned | Kể tiếp việc trong buổi học, không xảy ra trước việc nào → quá khứ đơn.",
        "The last time I ( ) to you, you (talked / had talked) about giving it up. | spoke | had spoken | Vế The last time là một mốc đã qua → quá khứ đơn. Đừng nhầm với mẫu It was the first time.",
        "The last time I spoke to you, you ( ) about giving it up. | talked | had talked | Kể việc ở đúng lần nói chuyện đó, không có tính trước sau → quá khứ đơn.",
        "The last time I spoke to you, you talked about giving it up. What ( )? | did you decide | had you decided | Hỏi về một việc đã qua: dùng thì đơn giản nhất → `did you decide`.",
    ]),
    (23, "W3D", B3 + " · bài D (trang 21)", "had + V3 hay had been + V-ing", "Gõ dạng đúng của động từ trong ngoặc: had + V3 hoặc had been + V-ing, có thể ở dạng phủ định. Kết quả, số lượng, trải nghiệm, động từ trạng thái: dạng đơn. Thời lượng kéo dài, dấu vết: dạng tiếp diễn.", "typed", [
        "By the time he died, Beethoven ( ㉠ ) (write) nine symphonies. | had written | Kết quả có số lượng (chín bản giao hưởng) xong trước mốc ông qua đời → had + V3. written đọc /ˈrɪtn/.",
        "We chose the Hotel Rio because we ( ㉠ ) (stay) there before. | had stayed | Trải nghiệm trước lúc chọn khách sạn, có `before` → had + V3. chose đọc /tʃəʊz/.",
        "We ( ㉠ ) (wait) for over an hour when the train finally arrived. | had been waiting;'d been waiting;had waited | Thời lượng kéo dài `for over an hour` tới lúc tàu đến → đáp án bài thi: had been waiting. had waited cũng đúng ngữ pháp.",
        "I was completely out of breath because I ( ㉠ ) (run). | had been running | Việc chạy vừa dừng, để lại dấu vết là hết hơi → đáp án bài thi had been + V-ing. breath đọc /breθ/.",
        "I ( ㉠ ) (see) the film before, so I knew how it ended. | had seen | Trải nghiệm trước đó, có `before` → had + V3. ended đọc /ˈendɪd/.",
        "When he got married, I ( ㉠ ) (know) Chris for about two years. | had known | Quen nhau trước mốc anh ấy cưới; know là động từ trạng thái → had + V3, không dùng tiếp diễn.",
        "Johnson ( ㉠ ) (get) ready for the race for six months and finally the big moment came. | had been getting | Cụm cố định get ready, thời lượng `for six months` → had been + V-ing.",
        "Vivian ( ㉠ ) (have) computer lessons for very long, so she wasn't sure how to use the Internet. | hadn't been having;had not been having;hadn't had;had not had | Phủ định, nhấn thời lượng `for very long` → đáp án bài thi hadn't been having. hadn't had cũng đúng. Cụm cố định: have lessons hoặc get lessons.",
        "Holly ( ㉠ ) (eat) oysters before, so she wasn't sure what to do with them. | hadn't eaten;had not eaten;had never eaten | Chưa từng có trải nghiệm này trước đó, có `before` → hadn't + V3.",
        "I ( ㉠ ) (listen) to my new CD for a few minutes when the CD player started making a funny noise. | had been listening;'d been listening;had listened;was listening | Thời lượng `for a few minutes` tới lúc đầu đĩa kêu → đáp án bài thi had been listening (nhấn quá trình trước mốc). Ngoài đời, had listened (nhấn việc xảy ra trước) hay was listening (nhấn lúc đầu đĩa kêu) cũng dùng được, tùy điều người nói muốn nhấn.",
    ]),
    # ---------------------------------------------------------------- week 2, day 4 (build day 24): Destination B2 Unit 3, E
    # Answers: the book's key. Not worked in class: the reasons are the course's own, written as the three steps of session 3.
    (24, "W4E", B3 + " · bài E (trang 21)", "Chọn một trong bốn thì quá khứ", "Chọn đáp án đúng. Dùng ba bước: (1) chuỗi việc, lặp lại, trạng thái → quá khứ đơn; (2) khoảng tạm thời bị cắt ngang → tiếp diễn; (3) xảy ra trước một mốc → had + V3 hoặc had been + V-ing.", "choice", [
        "My brother and I ( ) swimming almost every day last summer. | went | had been going | were going | had gone | Bước 1: `almost every day` là việc lặp lại → quá khứ đơn (đáp án bài thi).",
        "We ( ) when someone knocked at the door. | were talking | talked | had talked | were talked | Bước 2: đang nói chuyện thì có tiếng gõ cửa cắt ngang → quá khứ tiếp diễn. were talked sai vì không có dạng bị động ở đây.",
        "When the robbery happened, the security guard ( )! | was sleeping | slept | had slept | was slept | Bước 2: vụ trộm xảy ra giữa lúc người bảo vệ đang ngủ → quá khứ tiếp diễn.",
        "Jack ( ) chess before so I showed him what to do. | hadn't played | hadn't been playing | didn't play | wasn't playing | Bước 3: chưa từng có trải nghiệm này trước lúc tôi chỉ, có `before` → hadn't + V3 (đáp án bài thi).",
        "I wasn't sure how Belinda would react because I ( ) her long. | hadn't known | didn't know | wasn't knowing | hadn't been knowing | Bước 3: quen chưa lâu tính tới mốc đó; know là động từ trạng thái → hadn't + V3, không dùng tiếp diễn (đáp án bài thi).",
        "Ian ( ) at the factory long when he was made a manager. | hadn't been working | wasn't working | didn't work | wasn't worked | Bước 3: thời lượng làm việc chưa lâu tới lúc được lên quản lý → hadn't been + V-ing.",
        "I wanted to say goodbye to Jerry, but he ( ). | had already left | was already left | already left | had already been leaving | Bước 3: Jerry rời đi trước lúc tôi muốn chào → đáp án bài thi `had already left`. Tiếng Anh Mỹ thân mật có nói already left; was already left sai, had already been leaving không hợp nghĩa.",
        "When we got to the airport, I realised I ( ) my passport at home! | had left | was left | left | had been leaving | Bước 3: để quên hộ chiếu xảy ra trước lúc tới sân bay → đáp án bài thi `had left`. Văn nói đôi khi dùng left.",
    ]),
]


# Charts drawn from the books' figures (values read from the printed bars and rounded; shown as a native chart in the app)
CHARTS = {
    "U3C2": {"title_vi": "Phần trăm người lớn ở Anh từng mua sắm trực tuyến", "note_vi": "Số liệu đọc từ biểu đồ cột của sách, làm tròn.",
             "chart": {"type": "bar", "unit": "%", "categories": ["Nam", "Nữ", "Tất cả"], "series": [
                 {"name": "2005", "values": [20, 10, 15]}, {"name": "2010", "values": [50, 40, 45]},
                 {"name": "2015", "values": [60, 55, 57]}, {"name": "Hiện nay", "values": [70, 67, 66]}]}},
    "U1C4a": {"title_vi": "Số nhân viên của công ty (năm 1 đến năm 5)", "note_vi": "Số liệu đọc từ biểu đồ cột của sách, làm tròn.",
              "chart": {"type": "bar", "unit": "người", "categories": ["Năm 1", "Năm 2", "Năm 3", "Năm 4", "Năm 5"], "series": [{"name": "Số nhân viên", "values": [50, 65, 68, 88, 115]}]}},
    "U1C4b": {"title_vi": "Số nhân viên nghỉ việc trong vòng 5 năm (năm 1 đến năm 5)", "note_vi": "Số liệu đọc từ biểu đồ cột của sách, làm tròn.",
              "chart": {"type": "bar", "unit": "người", "categories": ["Năm 1", "Năm 2", "Năm 3", "Năm 4", "Năm 5"], "series": [{"name": "Nghỉ việc", "values": [38, 30, 22, 18, 14]}]}},
}


from day7 import SECTIONS as _S7  # noqa: E402  (Day 7: Destination C1&C2 Unit 2)

SECTIONS += _S7

from day89 import SECTIONS as _S89  # noqa: E402  (Days 8-9: Complete IELTS Unit 1, Cambridge 18 Test 1)

SECTIONS += _S89


# ---- Day 1: Destination C1&C2, Unit 1, exercises A and B (p. 8), key p. 281 -----------------------------------------
C12 = "Destination C1&C2, Unit 1"
SECTIONS += [
    (1, "CA", C12 + " · bài A (trang 8)", "Chia động từ: đơn hay tiếp diễn", "Gõ dạng đúng của động từ trong ngoặc: hiện tại đơn hay hiện tại tiếp diễn. Hỏi trước: người nói muốn nói thói quen, sự thật, hay việc đang xảy ra, tạm thời?", "typed", [
        "My brother ( ㉠ ) (do) a degree at university, so I don't see him very often, unfortunately. | is doing;'s doing | Việc đang diễn ra trong giai đoạn này, rồi sẽ kết thúc → tiếp diễn.",
        "My brother is doing a degree at university, so I ( ㉠ ) (see) him very often, unfortunately. | don't see;do not see | Việc lặp lại, và `very often` đi với phủ định → hiện tại đơn phủ định.",
        "Darren ( ㉠ ) usually get home until about eight o'clock. | doesn't;does not | Thói quen, phủ định ngôi thứ ba: `doesn't` + nguyên thể. `usually` đứng giữa `doesn't` và động từ.",
        "I'm sorry to hear that your parents ( ㉠ ) (get) divorced. | are getting | Một thay đổi đang diễn ra → tiếp diễn.",
        "You ( ㉠ ) (go) to the end of the street and turn right. | go | Chỉ đường → hiện tại đơn.",
        "You go to the end of the street and ( ㉠ ) (turn) right. | turn | Chỉ đường → hiện tại đơn.",
        "Why ( ㉠ ) ice float? | does | Sự thật khoa học → hiện tại đơn. Câu hỏi mượn `does` (ice là ngôi thứ ba số ít), động từ `float` về nguyên thể (đáp án của sách: does float).",
        "It's lovely now the evenings ( ㉠ ) (get) longer, isn't it? | are getting | Thay đổi đang diễn ra dần → tiếp diễn.",
        "My dad ( ㉠ ) (eat) meat at all – he's a vegetarian. | doesn't eat;does not eat | Thói quen cố định → đơn phủ định. `at all` nhấn mạnh phủ định.",
        "Actually, we ( ㉠ ) (listen) to The Libertines at all – this is Pete Doherty's second band, Babyshambles. | aren't listening;are not listening | Việc đang diễn ra lúc nói (đang nghe nhạc) → tiếp diễn phủ định.",
        "A man ( ㉠ ) (walk) into a bar. Ouch! Not a good idea to walk into an iron bar! | walks | Mở đầu một câu chuyện cười hoặc kể chuyện dùng hiện tại đơn.",
        "( ㉠ ) (you / phone) me from your mobile? The line's not very good. | are you phoning;'re you phoning | Đang gọi ngay lúc này (đường truyền kém lúc này) → tiếp diễn. Đáp án của sách: are phoning, ghép với you ở giữa thành `Are you phoning me…?`.",
        "( ㉠ ) (you / often / order) things online? | do you often order | Hỏi thói quen: `Do` + chủ ngữ + trạng từ + nguyên thể.",
        "There's an Englishman, an Irishman and a Scotsman. They ( ㉠ ) (walk) across the desert when one of them spots a camel in the distance … | are walking | Kể chuyện: hành động đang diễn ra thì bị cắt ngang bởi `spots` → tiếp diễn.",
        "Beckham ( ㉠ ) (have) control of the ball … It's Beckham … And he scores! | has | Bình luận trực tiếp trận đấu dùng hiện tại đơn. `have` ở đây là kiểm soát bóng.",
        "WOMAN ( ㉠ ) (give) €500 MILLION LOTTERY WIN TO CHARITY | gives | Tiêu đề báo dùng hiện tại đơn để đưa tin việc vừa xảy ra (sách ghi GIVES, viết hoa vì là tiêu đề). Chủ ngữ `woman` số ít nên có -s.",
        "My dad ( ㉠ ) (always / tell) jokes! They're usually rubbish, though. | is always telling;'s always telling | `always` + tiếp diễn để phàn nàn việc lặp lại quá mức.",
        "'Phil doesn't wear ties, does he?' 'Actually, he ( ㉠ ) (wear) a tie to work most days.' | does wear;wears | Cãi lại: có thể nhấn mạnh bằng `does wear`, hoặc đơn giản `wears` (đáp án của sách: does wear/wears).",
    ]),
    (1, "CB", C12 + " · bài B (trang 8)", "Mỗi chỗ trống một từ: cách nói thời gian", "Gõ đúng một từ cho mỗi chỗ trống. Đây là bài về cách nói tần suất và thời điểm: always, present, moment, being, rarely, every, never, time, right, days…", "typed", [
        "Why do you ( ㉠ ) leave the light on when you go out of the room? You wait till you start paying the electricity bill! | always | `always` + hiện tại đơn (hỏi vì khó chịu).",
        "Fifteen teachers are teaching here full-time at ( ㉠ ). | present | `at present` = hiện nay, lúc này.",
        "My sister's revising for her GCSEs at the ( ㉠ ). | moment | `at the moment` = lúc này; đi với tiếp diễn.",
        "I'm quite happy living at home for the time ( ㉠ ), but I guess I'll have to get my own place eventually. | being | `for the time being` = trong lúc này, tạm thời.",
        "It's true that Ralph calls us quite ( ㉠ ), but most students only call their parents when they need something, don't they? | rarely | `quite rarely` = khá hiếm khi; hợp với vế `only … when they need something`.",
        "We go to the cinema ( ㉠ ) now and then, but only if there's something good on. | every | `every now and then` = thỉnh thoảng.",
        "I'm alone in my study bedroom reading ( ㉠ ) of the time. | most;much;some | `most of the time` = phần lớn thời gian.",
        "Tim ( ㉠ ) goes out to play until he's done all his homework. I just don't allow it! | never | `never` + hiện tại đơn: quy tắc của người nói.",
        "I see Lucinda from ( ㉠ ) to time, but not on a regular basis. | time | `from time to time` = thỉnh thoảng.",
        "I'm sitting in the garden ( ㉠ ) now talking to you on my mobile. | right | `right now` = ngay lúc này; đi với tiếp diễn.",
        "That's the last ( ㉠ ) we're inviting Dave to one of our parties! | time | `That's the last time` + tiếp diễn: hàm ý bực mình, quyết định lúc này.",
        "Do young people these ( ㉠ ) have more free time than they did in the past? | days | `these days` = dạo này, ngày nay.",
        "My mum fills up with petrol ( ㉠ ) she goes to the supermarket. | whenever;when;if | `whenever` = mỗi khi; thói quen → đơn.",
        "I'm staying in ( ㉠ ) now, but I might go out a bit later on. | for | `for now` = lúc này, tạm thời.",
        "( ㉠ ) is the last time I ever order from that pizzeria. It was disgusting! | It;That | `That's/It's the last time I …` = lần cuối cùng.",
    ]),
]

from day25 import SECTIONS as _S25  # noqa: E402  (Week 2 · Day 5: Destination C1&C2 Unit 4, exercises A-D)

SECTIONS += _S25
from day26 import SECTIONS as _S26  # noqa: E402  (Week 2 · Day 6: The steam car, questions 24-26)
SECTIONS += _S26

# ---------------------------------------------------------------- week 3, day 1 (build day 31): Destination B2 Unit 5, A (items 1, 4, 6, 8, 9)
# Answers: the book's key (p. 232): all five are ticks; item 8 also accepts we're going to try / we're trying / to try.
# Reasons follow the course's session 5 (stage 1: every future is a prediction; stage 5: items 1, 4, 6, 8) and
# docs/WEEK3_PLAN.md, correction 1 (will is the natural form for a decision made while speaking).
B5 = "Destination B2, Unit 5"
SECTIONS += [
    (31, "F1A", B5 + " · bài A (trang 32)", "Phần trong «» đúng hay sai", "Phần trong ngoặc «» đúng thì chọn giữ nguyên; sai thì chọn cách sửa. Hỏi trước: câu này là một dự đoán, hay một quyết định? Quyết định lúc nói, hay đã có từ trước?", "choice", [
        "The universe «is going to continue» to expand for billions of years. | Đúng, giữ nguyên | Sai: tương lai rất xa phải dùng «will continue» | Sai: phải dùng hiện tại đơn «continues» | Đây là một dự đoán. Dự đoán thì will và be going to đều đúng, việc ở gần hay xa không quyết định thì, nên giữ nguyên. Đổi thành will continue cũng đúng, nhưng không bắt buộc.",
        "Do you think that, in the future, people «will live» to be hundreds of years old? | Đúng, giữ nguyên | Sai: phải dùng «are living» | Sai: phải dùng hiện tại đơn «live» | Dự đoán chung về tương lai → will đúng; are going to live cũng đúng. be + V-ing dùng cho việc đã hẹn, đã lên lịch, không dùng cho dự đoán chung. Khi đọc, bật đủ hai âm s trong hundreds of years.",
        "I know! «I'm going to have» a barbecue on my birthday! | Đúng, giữ nguyên | Sai: có «I know!» nên chỉ được dùng «I'll have» | Sai: phải dùng hiện tại đơn «I have» | Đáp án bài thi: giữ nguyên. Nếu I know! là ý vừa nảy ra lúc nói, I'll have là cách tự nhiên nhất; nếu là kế hoạch đã tính sẵn cho sinh nhật, I'm going to have hợp hơn. Cả hai đều đúng nên không có lỗi phải sửa.",
        "We've decided «we will try» that new restaurant after the play tomorrow night. | Đúng, giữ nguyên | Sai: sau «We've decided» chỉ được dùng «we're going to try» | Sai: phải dùng hiện tại đơn «we try» | Đáp án bài thi: giữ nguyên; we're going to try, we're trying và We've decided to try cũng đúng. Đã bàn từ trước, có thể đã đặt bàn: we're going to try hợp nhất. Vừa quyết định xong ngay lúc nói: we will try vẫn được. restaurant đọc hai âm tiết kiểu Anh: /ˈrestrɒnt/.",
        "«We're going to fly» to Jamaica in the summer. | Đúng, giữ nguyên | Sai: kế hoạch cho mùa hè phải dùng «We'll fly» | Sai: phải dùng hiện tại đơn «We fly» | Kế hoạch đã có, có thể đã đặt vé → be going to đúng; We're flying cũng đúng. Hiện tại đơn chỉ dùng cho lịch trình cố định mà người nói không đổi được, như giờ tàu chạy.",
    ]),
]

# ---------------------------------------------------------------- week 3, day 2 (build day 32): Destination B2 Unit 5, A (items 3, 5, 7, 10, 11)
# Answers: the book's key (p. 232): 3 I'll; 5 Shall/Can; 7 Will/Would/Could/Can you; 10 tick; 11 tick.
# Reasons follow session 5 (stage 2: offers, requests, rhetorical questions; stage 5: items 3, 5, 7; stage 6: items 10, 11)
# and docs/WEEK3_PLAN.md, corrections 2 to 4 (Are we going to…? asking about a plan is neutral; no Will I / Will we for
# offers and suggestions). Item 11: the class changes it to Shall we; the key keeps it, so the reason names the exam answer.
SECTIONS += [
    (32, "F2A", B5 + " · bài A (trang 32)", "Phần trong «» đúng hay sai", "Phần trong ngoặc «» đúng thì chọn giữ nguyên; sai thì chọn cách sửa. Hỏi trước: người nói đang đề nghị giúp, nhờ vả, rủ, hay hỏi một kế hoạch?", "choice", [
        "«I'm going to do» the washing-up tonight, if you like. | Sai: lời đề nghị giúp phải dùng «I'll do» | Đúng, giữ nguyên | Sai: phải dùng hiện tại đơn «I do» | `if you like` cho thấy đây là lời đề nghị giúp. Đề nghị giúp chỉ dùng will: I'll do the washing-up tonight, if you like. be going to nghe như báo một kế hoạch.",
        "«Will I» carry some of those bags for you, or can you manage? | Sai: phải dùng «Shall I» hoặc «Can I» | Đúng, giữ nguyên | Sai: phải dùng «Am I going to» | Lời đề nghị giúp dạng câu hỏi với I: Shall I (kiểu Anh) hoặc Can I. Không dùng Will I.",
        "«Are you going to» just hold this door open for me for a minute? Thanks a lot! | Sai: lời nhờ phải dùng «Will you» (hoặc Would, Could, Can you) | Đúng, giữ nguyên | Sai: phải dùng «Are you» | Đây là lời nhờ: Will you, Would you, Could you, Can you đều đúng. Dùng Are you going to để nhờ thì câu thành câu hỏi tu từ, nghe như ép và bất lịch sự.",
        "«Shall we» invite Tony and Tim round tonight? | Đúng, giữ nguyên | Sai: Shall chỉ đi với I, phải dùng «Will we» | Sai: phải dùng «Do we» | Rủ cùng làm: Shall we đúng. Shall đi được với I và we.",
        "«Are we going to» invite Tony and Tim round tonight? | Đúng, giữ nguyên | Sai: phải dùng «Do we» | Sai: phải dùng «Will we» | Đáp án bài thi: giữ nguyên; đây là câu hỏi về kế hoạch chung tối nay. Nếu muốn rủ, Shall we invite… tự nhiên hơn; còn hỏi Are we going to… với giọng gắt khi người kia đang lưỡng lự thì nghe như ép.",
    ]),
]

# ---------------------------------------------------------------- week 3, day 3 (build day 33): Destination B2 Unit 5, A (items 2, 12) and B (1-10)
# Answers: the book's key (p. 232): A2 You're going to; A12 Are you going to / Are you going to go to;
# B 1 both; 2 I'm going to do; 3 both; 4 going to buy; 5 both; 6 both; 7 both; 8 Are they broadcasting; 9 leaves; 10 both.
# Reasons follow session 5 (stage 3: plans and appointments, present evidence, present simple for the future) and
# session 6 (stage 1: B1-B10). Where the class prefers one of two keyed forms (B6 Does, B7 Are they going to, B10 Does),
# the answer stays the book's "both" and the reason names the exam answer.
SECTIONS += [
    (33, "F3A", B5 + " · bài A (trang 32)", "Phần trong «» đúng hay sai", "Phần trong ngoặc «» đúng thì chọn giữ nguyên; sai thì chọn cách sửa. Hỏi trước: có dấu hiệu trước mắt không? Đây là câu nhờ, hay câu hỏi về kế hoạch đã có?", "choice", [
        "Look out! «You will hit» the car in front! | Sai: dấu hiệu trước mắt phải dùng «You're going to hit» | Đúng, giữ nguyên | Sai: phải dùng hiện tại đơn «You hit» | Look out!: người nói thấy rõ chiếc xe sắp đâm ngay trước mắt → be going to: You're going to hit the car in front!",
        "«Will you go» to Jason's party next Saturday? | Sai: hỏi kế hoạch đã có phải dùng «Are you going to (go)» | Đúng, giữ nguyên | Sai: phải dùng «Shall you go» | Hỏi người nghe đã định làm gì vào thứ Bảy tới → Are you going to Jason's party? hoặc Are you going to go to Jason's party? Will you go…? nghe như một lời nhờ (đi giúp tôi), hoặc như bắt người nghe quyết định ngay lúc này.",
    ]),
    (33, "F3B", B5 + " · bài B (trang 32)", "Khoanh dạng đúng, có câu đúng cả hai", "Chọn dạng đúng; nếu cả hai dạng trong ngoặc «» đều đúng thì chọn Cả hai đều đúng. Hỏi: dự đoán, kế hoạch đã có, việc đã sắp xếp, hay lịch trình cố định?", "choice", [
        "«We aren't / We're not» going to miss the train, are we? | Cả hai đều đúng | Chỉ «We aren't» | Chỉ «We're not» | Hai cách rút gọn của we are not đều đúng. Khi nói, We're not dễ nhấn vào chữ not hơn.",
        "I think «I'm going to do / I'm doing» really badly in the English test tomorrow. | Chỉ «I'm going to do» | Chỉ «I'm doing» | Cả hai đều đúng | I think … làm bài rất tệ là một dự đoán, không phải việc đã sắp xếp → I'm going to do. be + V-ing không dùng cho dự đoán.",
        "Josh «is going to sing / is singing» a song in the school talent contest next week. | Cả hai đều đúng | Chỉ «is going to sing» | Chỉ «is singing» | Tiết mục đã đăng ký cho cuộc thi tuần sau: kế hoạch (is going to sing) hay việc đã sắp xếp (is singing) đều đúng.",
        "I'm «going to buy / buying» a big yacht if I can when I'm older. | Chỉ «going to buy» | Chỉ «buying» | Cả hai đều đúng | Đây là một ý định cho tương lai xa, chưa sắp xếp gì → going to buy. be + V-ing chỉ dùng cho việc đã sắp xếp.",
        "Sports Day is «going to be / being» held on the last day of term. | Cả hai đều đúng | Chỉ «going to be» | Chỉ «being» | Ngày hội thể thao đã lên lịch vào ngày cuối kỳ: is going to be held hay is being held đều đúng.",
        "«Does / Will» the concert on Thursday last more than two hours? | Cả hai đều đúng | Chỉ «Does» | Chỉ «Will» | Đáp án bài thi: cả hai. Does tự nhiên hơn khi người hỏi chỉ muốn biết thông tin đã cố định của buổi hòa nhạc, không đoán gì cả; Will dùng khi hỏi ý đoán của người nghe.",
        "«Are they going to broadcast / Will they broadcast» the music awards live tomorrow night? | Cả hai đều đúng | Chỉ «Are they going to broadcast» | Chỉ «Will they broadcast» | Đáp án bài thi: cả hai. Lễ trao giải truyền hình trực tiếp chắc chắn đã có kế hoạch từ trước, nên Are they going to broadcast hợp hơn.",
        "«Do they broadcast / Are they broadcasting» the music awards live tomorrow night? | Chỉ «Are they broadcasting» | Chỉ «Do they broadcast» | Cả hai đều đúng | Phát sóng trực tiếp tối mai là việc nhà đài đã sắp xếp, không phải một lịch cố định như giờ tàu → Are they broadcasting. Hiện tại đơn dành cho lịch trình cố định.",
        "According to the timetable, the train for Oxford «leaves / is leaving» at 10.15. | Chỉ «leaves» | Chỉ «is leaving» | Cả hai đều đúng | According to the timetable: lịch trình cố định, người nói không đổi được → hiện tại đơn leaves.",
        "«Does the restaurant open / Is the restaurant opening» next Sunday? | Cả hai đều đúng | Chỉ «Does the restaurant open» | Chỉ «Is the restaurant opening» | Đáp án bài thi: cả hai. Does the restaurant open… tự nhiên hơn khi hỏi nhà hàng có mở cửa hôm đó không; Is the restaurant opening… hợp khi hỏi về ngày khai trương.",
    ]),
]

# ---------------------------------------------------------------- week 3, day 4 (build day 34): Destination B2 Unit 5, C (1-5) and D (1-10)
# Answers: the book's key (p. 232): C 1 have been; 2 be; 3 will not / won't be; 4 be; 5 "studying" — a misprint: the gap
# stands before "studying physics", so the answer is "have been" (future perfect continuous). D as keyed.
# Reasons follow session 5 (stage 4: will have done, will be doing, will have been doing; by, not in) and session 6
# (stages 1-2: C, D; the position of probably, corrected to the standard rule: after will, before won't).
SECTIONS += [
    (34, "F4C", B5 + " · bài C (trang 32)", "Điền một từ hoặc cụm ngắn", "Gõ một từ hoặc một cụm ngắn vào chỗ trống. Hỏi: tại mốc đó việc đang diễn ra, hay việc đã kéo dài được bao lâu tính đến mốc đó?", "typed", [
        "At the end of this month, I'll ( ㉠ ) working on my physics project for about six weeks. | have been | Tính đến cuối tháng đã làm được sáu tuần và vẫn làm tiếp → tương lai hoàn thành tiếp diễn: I'll have been working.",
        "I'll ( ㉠ ) spending the whole day in the physics lab next Saturday doing experiments. | be | Cả ngày thứ Bảy tới việc đang diễn ra → tương lai tiếp diễn: I'll be spending.",
        "In fact, I ( ㉠ ) playing football the weekend after either, because I've got to go back to the lab then, too. | won't be;will not be;am not;'m not | Đáp án bài thi: won't be (phủ định của tương lai tiếp diễn); am not (việc đã sắp xếp) cũng đúng.",
        "I guess I'll ( ㉠ ) doing lots of similar projects when I'm at university. | be | Việc sẽ đang làm trong thời gian học đại học → I'll be doing.",
        "When I leave university in about four years, I will ( ㉠ ) studying physics for over thirteen years. | have been | Tính đến lúc ra trường đã học được hơn mười ba năm → will have been studying. Sau when vẫn chia hiện tại đơn (leave).",
    ]),
    (34, "F4D", B5 + " · bài D (trang 33)", "Tương lai hoàn thành hay hoàn thành tiếp diễn", "Chia động từ trong ngoặc ở tương lai hoàn thành (will have + V3) hoặc tương lai hoàn thành tiếp diễn (will have been + V-ing). Hỏi: việc đã xong, hay đã làm được bao lâu và còn tiếp?", "typed", [
        "I ( ㉠ ) (cook) dinner by the time you get home. | will have cooked;'ll have cooked | Bữa tối xong trước lúc bạn về → will have cooked. Sau by the time chia hiện tại đơn.",
        "In a few minutes, I ( ㉠ ) (wait) here for Craig for over two hours. Where can he be? | will have been waiting;'ll have been waiting | Đã đợi được hơn hai tiếng và vẫn đang đợi → will have been waiting.",
        "We'll be halfway through the sponsored swim in one hour, so we ( ㉠ ) (swim) for forty-eight hours non-stop by then. | will have been swimming;'ll have been swimming | Mới được nửa chặng, còn bơi tiếp → will have been swimming.",
        "They ( ㉠ ) (not / finish) painting the house by the time we get back from holiday. | won't have finished;will not have finished | Đến lúc về vẫn chưa xong → phủ định của tương lai hoàn thành: won't have finished.",
        "If she's still on the phone at eight o'clock, ( ㉠ ) (Jan / talk) to Melissa for over two hours. | Jan will have been talking;Jan'll have been talking | Vẫn đang nói và đã được hơn hai tiếng → Jan will have been talking.",
        "At six o'clock this evening, we ( ㉠ ) (not / climb) for five hours but for seven hours! | won't have been climbing;will not have been climbing | Nói về khoảng thời gian đã leo, việc vẫn đang tiếp diễn → won't have been climbing.",
        "This time next month, you ( ㉠ ) (probably / pass) your driving test! | 'll probably have passed;will probably have passed;probably will have passed | Đáp án bài thi: you'll probably have passed (câu khẳng định: probably đứng sau will). probably will have passed cũng được chấp nhận; cách này nhấn vào will.",
        "( ㉠ ) (you / do) all your homework by bedtime? | Will you have done | Hỏi việc đã xong trước giờ đi ngủ chưa → Will you have done.",
        "Tomorrow, ( ㉠ ) (Elaine / work) on the project for ten days. | Elaine will have been working;Elaine'll have been working;Elaine will have worked;Elaine'll have worked | Đáp án bài thi: Elaine will have been working (làm được mười ngày, còn làm tiếp). Elaine will have worked cũng đúng.",
        "We ( ㉠ ) (probably / not / leave) by the time you get home. | probably won't have left;probably will not have left;will probably not have left | Câu phủ định: probably đứng trước won't: we probably won't have left.",
    ]),
]

from day35 import SECTIONS as _S35  # noqa: E402  (Week 3 · Day 5: Destination C1&C2 Unit 6, exercises A-D)

SECTIONS += _S35
from day37 import SECTIONS as _S37  # noqa: E402  (Week 3 · Day 7: Working at Milo's Restaurants, typed answers)
SECTIONS += _S37
from day45 import SECTIONS as _S45  # noqa: E402  (Week 4 · Day 5: Destination C1&C2 Unit 8, exercises A-D)
SECTIONS += _S45
from day46 import SECTIONS as _S46  # noqa: E402  (Week 4 · Day 6: An ideal city, summary and articles)
SECTIONS += _S46
from day47 import SECTIONS as _S47  # noqa: E402  (Week 4 · Day 7: articles and tenses of the recording)
SECTIONS += _S47

# ---------------------------------------------------------------- week 4, day 1 (build day 41): Destination B2 Unit 7, A (items 4, 6, 7) and B (items 1, 4, 6, 7)
# Answers: the book's key (p. 233): A 4 a headache; 6 a waiter; 7 a taxi. B 1 A (a); 4 A (a); 6 B (an); 7 A (a).
# Reasons follow the course's session 7 (stages 1-2: the four conditions of a, an by sound; stage 6: A4, A6, A7, B1, B4,
# B6, B7 as corrected in class: a headache is countable, work as a + job, take a taxi = any taxi; unique starts with /j/;
# the h of honour is silent).
B7 = "Destination B2, Unit 7"
SECTIONS += [
    (41, "A1A", B7 + " · bài A (trang 44)", "Chọn từ hoặc cụm đúng", "Chọn cách viết đúng. Hỏi trước: danh từ này đếm được không, số ít không, người nghe đã biết là cái nào chưa?", "choice", [
        "Jane had to go home from school because she had «…». | a headache | the headache | headache | headache luôn là danh từ đếm được; nhắc lần đầu, chưa xác định → a headache. Không viết have headache.",
        "My cousin works as «…» in a café near where we live. | a waiter | waiter | the waiter | work as + a / an + nghề: một người trong nghề đó. Không bỏ a.",
        "The underground doesn't run this late so we'll have to take «…». | a taxi | the taxi | taxi | take a taxi: bắt một chiếc bất kỳ, chiếc nào cũng được, nên dùng a.",
    ]),
    (41, "A1B", B7 + " · bài B (trang 44)", "Chọn a, an, the, hoặc không cần từ nào", "Chọn đáp án đúng. Không cần từ nào thì chọn «không cần từ». Nhìn âm đọc đầu tiên của từ phía sau, không nhìn chữ cái.", "choice", [
        "Oh, I didn't tell you! We've got «…» new English teacher. | a | an | the | không cần từ | Một giáo viên, nhắc lần đầu, người nghe chưa biết là ai → a. new bắt đầu bằng phụ âm nên không dùng an.",
        "The prize is «…» unique opportunity to travel the world! | a | an | the | không cần từ | unique đọc /juˈniːk/: âm đầu là /j/, không phải nguyên âm → a, giống a university.",
        "It's «…» honour to be here this evening to speak to you. | an | a | the | không cần từ | honour đọc /ˈɒnə(r)/: chữ h không đọc, âm đầu là nguyên âm → an. Cụm cố định: It's an honour to…",
        "There's «…» good chance we'll be late for the meeting. | a | an | the | không cần từ | There's a good chance…: một khả năng, nhắc lần đầu → a.",
    ]),
]

# ---------------------------------------------------------------- week 4, day 2 (build day 42): Destination B2 Unit 7, A (items 1, 3, 10) and B (items 2, 5, 8, 10)
# Answers: the book's key (p. 233): A 1 the evening; 3 the bus; 10 in the 1920s. B 2 C (the); 5 C (the); 8 C (the); 10 D (no word).
# Reasons follow session 7 (stages 3-4; stage 6 as corrected in class: in the evening; catch the bus, a route and a timetable
# known to both; decades take the and s; the DVD you asked to borrow and the glass in your bedroom window are specified by
# what follows; the Mediterranean, a sea; Venus, a planet other than the earth). A3: the book table gives catch a/the bus,
# but the item offers only bus / the bus (docs/WEEK4_PLAN.md, correction 11).
SECTIONS += [
    (42, "A2A", B7 + " · bài A (trang 44)", "Chọn từ hoặc cụm đúng", "Chọn cách viết đúng. Hỏi trước: danh từ này đã được xác định chưa, hay thuộc một nhóm luôn có the?", "choice", [
        "I love this time in «…» when the sun is going down. | the evening | evening | an evening | Buổi trong ngày sau in: in the morning, in the afternoon, in the evening. Khác với every evening, at night (không có the).",
        "It's too far to walk so I think I'll catch «…». | the bus | bus | buses | catch the bus: chuyến xe buýt theo tuyến và giờ mà cả hai người đều biết. catch a bus cũng đúng, nhưng ở đây chọn the bus; bus đứng một mình là sai vì bus đếm được, buses không hợp vì chỉ đi một chuyến.",
        "Jazz music appeared in America «…». | in the 1920s | in 1920s | in the 1920 | Thập kỷ: in the + năm + s. in the 1920s là từ 1920 đến 1929.",
    ]),
    (42, "A2B", B7 + " · bài B (trang 44)", "Chọn a, an, the, hoặc không cần từ nào", "Chọn đáp án đúng. Không cần từ nào thì chọn «không cần từ». Hỏi trước: cụm phía sau danh từ có cho biết là cái nào không?", "choice", [
        "Here's «…» DVD you asked to borrow. | the | a | an | không cần từ | `you asked to borrow` cho biết là chiếc DVD nào → the.",
        "It looks like «…» glass in your bedroom window is cracked. | the | a | an | không cần từ | `in your bedroom window` xác định tấm kính nào → the. Ở đây glass là tấm kính cụ thể, không phải chất liệu kính nói chung.",
        "Reports are coming in of a major oil spill in «…» Mediterranean. | the | a | an | không cần từ | Tên biển luôn có the: the Mediterranean (đọc /ˌmedɪtəˈreɪniən/).",
        "Do you think that they'll ever send a manned mission to «…» Venus? | không cần từ | the | a | an | Tên hành tinh (trừ the earth / Earth) không có the: Venus, Mars, Jupiter.",
    ]),
]

# ---------------------------------------------------------------- week 4, day 3 (build day 43): Destination B2 Unit 7, A (items 2, 5, 8, 9) and B (items 3, 9)
# Answers: the book's key (p. 233): A 2 cricket; 5 prison; 8 music; 9 chemistry. B 3 D (no word); 9 D (no word).
# Reasons follow session 7 (stages 4-5; stage 6 as corrected in class: a sport, prison as a concept, music in general, a
# school subject; coffee as a substance, like sand or dust; at night, a fixed phrase).
SECTIONS += [
    (43, "A3A", B7 + " · bài A (trang 44)", "Chọn từ hoặc cụm đúng", "Chọn cách viết đúng. Hỏi trước: danh từ này là khái niệm chung, hay một thứ đã xác định?", "choice", [
        "People play «…» in South Africa, Australia and Sri Lanka. | cricket | the cricket | a cricket | Môn thể thao nói chung → không mạo từ: play cricket, play football.",
        "The robber was sent to «…» for a total of three years. | prison | the prison | a prison | be sent to prison: bị đi tù, nói về mục đích, khái niệm → không mạo từ. the prison là chính tòa nhà nhà tù.",
        "I like to listen to «…» in my free time. | music | the music | a music | Âm nhạc nói chung → không mạo từ. the music chỉ dùng khi đã xác định (the music in this film).",
        "My favourite subject at school is «…». | chemistry | the chemistry | a chemistry | Môn học → không mạo từ. the chemistry thường dùng khi nói một mối liên hệ hay một ngành cụ thể (the chemistry between them, the chemistry of carbon).",
    ]),
    (43, "A3B", B7 + " · bài B (trang 44)", "Chọn a, an, the, hoặc không cần từ nào", "Chọn đáp án đúng. Không cần từ nào thì chọn «không cần từ».", "choice", [
        "We're out of «…» coffee, so could you get some from the supermarket? | không cần từ | a | an | the | coffee ở đây là cà phê bột, một chất như cát hay gạo → không đếm được, không mạo từ. two coffees chỉ dùng khi gọi hai cốc.",
        "I went to see the doctor because I'm finding it difficult to sleep at «…» night. | không cần từ | a | an | the | at night là cụm cố định, không có mạo từ; khác với in the morning, in the evening.",
    ]),
]

# ---------------------------------------------------------------- week 4, day 4 (build day 44): Destination B2 Unit 7, C (extra word, 10 lines) and E (ten mistakes)
# Answers as corrected in class (session 9, stages 2-3): C 1 The (many people), 2 a (sudden fame), 3 an (unforgiving),
# 4 the (privacy), 5 a (someone), 6 the (serious crime), 7 a (most stress), 8 the (cameras), 9 an (innocent people),
# 10 the (scandal). E: an important news → important news; informations → information; glasses → glass; clothes was → were;
# hairs → hair; a jean → jeans; Much people → Many people; knowledges → knowledge; advice are → is; another news → more news.
# "the visitors" (E, line 7) is right: the aliens were mentioned before. C7: the book's answer removes a; the natural
# phrase is "under the most stress", but only one word may be removed (docs/WEEK4_PLAN.md, correction 18).
SECTIONS += [
    (44, "A4C", B7 + " · bài C (trang 44)", "Tìm chữ thừa trong mỗi dòng", "Đoạn văn Being in the news, đọc từng dòng: mỗi dòng có đúng một chữ thừa. Chọn chữ đó. Soát theo hai bước: đếm được hay không, rồi đã xác định chưa.", "choice", [
        "Dòng 1: The many people who appear in the news for the first time | The | appear | who | the first | Nhiều người nói chung, chưa xác định → many people, không có the. the news, the first time vẫn đúng.",
        "Dòng 2: find that a sudden fame has a negative effect on their lives. | a (trước sudden) | a (trước negative) | their | has | fame (danh tiếng) không đếm được → không có a. effect đếm được nên a negative effect đúng.",
        "Dòng 3: The national press can be an unforgiving and the loss of | an | The | be | the | unforgiving là tính từ đứng sau be, không có danh từ theo sau → không có an.",
        "Dòng 4: the privacy that comes with fame is an extra problem at a | the (trước privacy) | an | at | a | the loss of privacy: the thuộc loss; privacy là khái niệm chung nên không có the.",
        "Dòng 5: difficult time. This is especially the case when a someone is | a | the | when | especially | someone đã là đại từ, không đi với a.",
        "Dòng 6: in the news because of a tragedy or the serious crime. Just | the (trước serious) | a | the (trước news) | of | a tragedy or a serious crime: hai danh từ liệt kê cùng chưa xác định, không có the. Câu sách lược bớt a thứ hai (cách viết lược).",
        "Dòng 7: at the moment when you are under a most stress, you find | a | the | you | when | stress không đếm được → không có a. Cách nói tự nhiên là under the most stress, nhưng bài chỉ cho bỏ một chữ.",
        "Dòng 8: microphones and the cameras in your face. The media have | the (trước cameras) | The | your | and | microphones and cameras: hai danh từ liệt kê cùng chưa xác định, không có the.",
        "Dòng 9: a responsibility to inform the public, but an innocent people | an | a | the | but | people là số nhiều → không có an.",
        "Dòng 10: are often hurt by the demand for the scandal. | the (trước scandal) | the (trước demand) | by | often | the demand for scandal: the thuộc demand; scandal là khái niệm chung nên không có the.",
    ]),
    (44, "A4E", B7 + " · bài E (trang 45)", "Tìm lỗi trong đoạn văn Newflash!", "Mỗi câu là một dòng của đoạn bản tin. Chọn chữ sai trong dòng đó. Dòng 6 và 8 có hai lỗi, nên mỗi dòng có hai câu. Đọc theo mạch: chữ đúng ngữ cảnh thì đừng sửa.", "choice", [
        "Dòng 1: We interrupt your usual schedule to bring you an important news. | an | your | usual | bring | news không đếm được → không có an: important news (hoặc some important news).",
        "Dòng 2: We are receiving informations about a spaceship that has landed outside the White House. | informations | are receiving | a spaceship | the White House | information không đếm được → không thêm s.",
        "Dòng 3: The large ship seems to be made of glasses. | glasses | The | seems | made | Chất liệu kính: made of glass, không đếm được. glasses là cặp kính.",
        "Dòng 4: Eye-witnesses described them as short and said their clothes was made | was | described | their | short | clothes luôn số nhiều → were.",
        "Dòng 5: of metal and their hairs was bright green. | hairs | metal | their | bright | hair (cả mái tóc) không đếm được → hair was.",
        "Dòng 6 (lỗi thứ nhất): Strangely, one of them appeared to be wearing a jean. | a jean | Strangely | one of them | appeared | jeans luôn số nhiều → wearing jeans.",
        "Dòng 6 (lỗi thứ hai): Much people said that they seemed to be friendly. | Much | said | seemed | friendly | people số nhiều, đếm được → Many people.",
        "Dòng 8 (lỗi thứ nhất): ... in the hope that we can exchange knowledges. | knowledges | the hope | can | exchange | knowledge không đếm được → không thêm s.",
        "Dòng 8 (lỗi thứ hai): Police advice are to stay indoors and under no circumstances approach the spaceship. | are | Police | indoors | the spaceship | advice không đếm được → động từ số ít: is.",
        "Dòng 9: We will be back with another news as soon as we can. | another | We will | as soon as | back | another chỉ đi với danh từ đếm được số ít; news không đếm được → more news.",
    ]),
]

# ---------------------------------------------------------------- week 5, day 1 (build day 51): Destination B2 Unit 9, C (items 1-10)
# Answers: the book's key for Unit 9 C, confirmed against the box and the grammar of each line: 1 leaves; 2 'll call;
# 3 're taking; 4 've been; 5 find; 6 've got; 7 's been working; 8 get; 9 don't forget; 10 don't want.
# Reasons follow session 8, stage 3 (the first conditional with present continuous, present perfect or should in the
# if-clause, and should, might, imperatives or Let's in the main clause). Items 4 and 7 take the present perfect
# (all day, lately), not "are" or "is working" as read in class (docs/WEEK5_PLAN.md, correction 5). Wrong options are
# forms no one would defend in the sentence: will after if, would with a present if-clause; no bare past where a
# real-past if or a second conditional could be argued (senior review, items 3 and 4).
B9 = "Destination B2, Unit 9"
SECTIONS += [
    (51, "B9C", B9 + " · bài C (trang 56)", "Chọn dạng đúng của động từ", "Mỗi câu là một câu điều kiện loại 1 hoặc một biến thể của nó. Hỏi trước: chỗ trống ở mệnh đề if hay mệnh đề chính? Mệnh đề if không dùng will.", "choice", [
        "If she «…» at five o'clock, she'll be there by half past seven. | leaves | will leave | left | Loại 1: mệnh đề if dùng hiện tại đơn, kể cả khi nói về tương lai. Rời đi lúc năm giờ thì bảy rưỡi tới nơi: leave hợp nghĩa.",
        "We «…» you if we have any problems. | 'll call | would call | called | Mệnh đề if ở hiện tại (have) → vế chính của loại 1: will + động từ nguyên thể. would đi với loại 2, không đi với if + hiện tại.",
        "It might not be a good idea to go out tonight if you «…» an important test in the morning. | 're taking | will take | would take | Một việc đã lên lịch cho sáng mai → mệnh đề if dùng hiện tại tiếp diễn. Vế chính dùng might thay will, câu vẫn là loại 1.",
        "If you «…» ill all day, you shouldn't come to the club tonight. | 've been | will be | would be | all day: ốm từ sáng đến giờ → hiện tại hoàn thành trong mệnh đề if. Vế chính dùng shouldn't để khuyên, thay will.",
        "If you should «…» my wallet, call me on my mobile immediately! | find | to find | found | if + should + động từ nguyên thể: lịch sự, ít khả năng. Vế chính là câu mệnh lệnh, không có will.",
        "Let's get a different DVD if you «…» that one already. | 've got | will get | would get | 've got = have (sở hữu, cách nói Anh–Anh); nghĩa vẫn là hiện tại. Vế chính Let's… là lời đề nghị, thay will.",
        "If Sean «…» so hard lately, he'll welcome the chance to have a few days off. | 's been working | will work | would work | lately: làm việc vất vả kéo dài đến bây giờ → hiện tại hoàn thành tiếp diễn trong mệnh đề if. Vế chính vẫn là will.",
        "If you're going into town, «…» a video for tonight while you're there! | get | will get | got | Mệnh đề if dùng hiện tại tiếp diễn (đang định đi); vế chính là câu mệnh lệnh: động từ nguyên thể get.",
        "If you see Carol tonight, «…» to say hello from me! | don't forget | won't forget | didn't forget | Vế chính là câu mệnh lệnh phủ định: don't + động từ nguyên thể. Câu mệnh lệnh không có chủ ngữ.",
        "Don't feel you have to come if you «…» to. | don't want | won't want | didn't want | Vế chính là câu mệnh lệnh (Don't feel…); mệnh đề if dùng hiện tại đơn, phủ định: don't want.",
    ]),
]
