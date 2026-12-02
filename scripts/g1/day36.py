"""Week 3 · Day 6 (build day 36): reading "Living with artificial intelligence" (Cambridge IELTS 18, Test 2, Reading
Passage 2, questions 14-26; passage pp. 43-44, questions pp. 45-47, key p. 122).

Method: session 6 of the course, stages 5-6 (docs/WEEK3_PLAN.md, day 6): use the map of the passage (each paragraph
summed up first) to find the place of an answer in seconds; Yes / No / Not Given checked chunk by chunk (No needs an
idea that says the opposite, Not Given lacks one chunk; beware a statement that keeps a word of the passage and adds an
idea the passage does not have); for a summary with a list, read the words around each gap to know what kind of word
fits; count your wrong answers and go back to the step that failed. Session 4's paragraph summary (keyword chains) is
kept from Week 2.
Questions 14-19 (A-D) and 20-23 (Yes / No / Not Given) are choices as in the book. Questions 24-26 pick from a list of
six phrases; the app offers five of them for each gap (options are capped at five), leaving out one phrase that cannot
fit that gap. The paragraphs are numbered 1-11, as the questions name them by position ("the fourth paragraph").
Key: 14 C 15 A 16 B 17 D 18 C 19 D 20 YES 21 NOT GIVEN 22 NO 23 YES 24 C 25 A 26 E.
"""
from __future__ import annotations

C18 = "Cambridge IELTS 18, Test 2"

TITLE = "Living with artificial intelligence"
SUBTITLE = ("Powerful artificial intelligence (AI) needs to be reliably aligned with human values, but does this mean AI will "
            "eventually have to police those values?")
PARAS = {
    "1": ("This has been the decade of AI, with one astonishing feat after another. A chess-playing AI that can defeat not only all "
          "human chess players, but also all previous human-programmed chess machines, after learning the game in just four hours? "
          "That's yesterday's news, what's next? True, these prodigious accomplishments are all in so-called narrow AI, where machines "
          "perform highly specialised tasks. But many experts believe this restriction is very temporary. By mid-century, we may have "
          "artificial general intelligence (AGI) – machines that can achieve human-level performance on the full range of tasks that we "
          "ourselves can tackle."),
    "2": ("If so, there's little reason to think it will stop there. Machines will be free of many of the physical constraints on "
          "human intelligence. Our brains run at slow biochemical processing speeds on the power of a light bulb, and their size is "
          "restricted by the dimensions of the human birth canal. It is remarkable what they accomplish, given these handicaps. But "
          "they may be as far from the physical limits of thought as our eyes are from the incredibly powerful Webb Space Telescope."),
    "3": ("Once machines are better than us at designing even smarter machines, progress towards these limits could accelerate. What "
          "would this mean for us? Could we ensure a safe and worthwhile coexistence with such machines? On the plus side, AI is "
          "already useful and profitable for many things, and super AI might be expected to be super useful, and super profitable. "
          "But the more powerful AI becomes, the more important it will be to specify its goals with great care. Folklore is full of "
          "tales of people who ask for the wrong thing, with disastrous consequences – King Midas, for example, might have wished that "
          "everything he touched turned to gold, but didn't really intend this to apply to his breakfast."),
    "4": ("So we need to create powerful AI machines that are 'human-friendly' – that have goals reliably aligned with our own values. "
          "One thing that makes this task difficult is that we are far from reliably human-friendly ourselves. We do many terrible "
          "things to each other and to many other creatures with whom we share the planet. If superintelligent machines don't do a "
          "lot better than us, we'll be in deep trouble. We'll have powerful new intelligence amplifying the dark sides of our own "
          "fallible natures."),
    "5": ("For safety's sake, then, we want the machines to be ethically as well as cognitively superhuman. We want them to aim for "
          "the moral high ground, not for the troughs in which many of us spend some of our time. Luckily they'll be smart enough for "
          "the job. If there are routes to the moral high ground, they'll be better than us at finding them, and steering us in the "
          "right direction."),
    "6": ("However, there are two big problems with this utopian vision. One is how we get the machines started on the journey, the "
          "other is what it would mean to reach this destination. The 'getting started' problem is that we need to tell the machines "
          "what they're looking for with sufficient clarity that we can be confident they will find it – whatever 'it' actually turns "
          "out to be. This won't be easy, given that we are tribal creatures and conflicted about the ideals ourselves. We often ignore "
          "the suffering of strangers, and even contribute to it, at least indirectly. How then, do we point machines in the direction "
          "of something better?"),
    "7": ("As for the 'destination' problem, we might, by putting ourselves in the hands of these moral guides and gatekeepers, be "
          "sacrificing our own autonomy – an important part of what makes us human. Machines who are better than us at sticking to the "
          "moral high ground may be expected to discourage some of the lapses we presently take for granted. We might lose our freedom "
          "to discriminate in favour of our own communities, for example."),
    "8": ("Loss of freedom to behave badly isn't always a bad thing, of course: denying ourselves the freedom to put children to work "
          "in factories, or to smoke in restaurants are signs of progress. But are we ready for ethical silicon police limiting our "
          "options? They might be so good at doing it that we won't notice them; but few of us are likely to welcome such a future."),
    "9": ("These issues might seem far-fetched, but they are to some extent already here. AI already has some input into how "
          "resources are used in our National Health Service (NHS) here in the UK, for example. If it was given a greater role, it "
          "might do so much more efficiently than humans can manage, and act in the interests of taxpayers and those who use the "
          "health system. However, we'd be depriving some humans (e.g. senior doctors) of the control they presently enjoy. Since "
          "we'd want to ensure that people are treated equally and that policies are fair, the goals of AI would need to be specified "
          "correctly."),
    "10": ("We have a new powerful technology to deal with – itself, literally, a new way of thinking. For our own safety, we need to "
           "point these new thinkers in the right direction, and get them to act well for us. It is not yet clear whether this is "
           "possible, but if it is, it will require a cooperative spirit, and a willingness to set aside self-interest."),
    "11": ("Both general intelligence and moral reasoning are often thought to be uniquely human capacities. But safety seems to require "
           "that we think of them as a package: if we are to give general intelligence to machines, we'll need to give them moral "
           "authority, too. And where exactly would that leave human beings? All the more reason to think about the destination now, "
           "and to be careful about what we wish for."),
}
TEXT = f"{TITLE}\n{SUBTITLE}\n" + "\n".join(f"{k}  {v}" for k, v in PARAS.items())


def abcd(prompt: str, letter: str, opts: list[str], why: str):
    right = opts[ord(letter) - 65]
    return (prompt, [right] + [t for t in opts if t != right], why, list(opts))


YNNG = ["YES", "NO", "NOT GIVEN"]


def ynng(prompt: str, right: str, why: str):
    return (prompt, [right] + [t for t in YNNG if t != right], why, list(YNNG))


PHRASES = {"A": "medical practitioners", "B": "specialised tasks", "C": "available resources",
           "D": "reduced illness", "E": "professional authority", "F": "technology experts"}


def pick(prompt: str, right: str, left_out: str, why: str):
    """One gap of the summary: five of the six phrases (book letters kept), the right one first."""
    letters = [k for k in PHRASES if k != left_out]
    label = {k: f"{k}. {PHRASES[k]}" for k in letters}
    return (prompt, [label[right]] + [label[k] for k in letters if k != right], why, [label[k] for k in letters])


MC_QS = [
    abcd("Câu 14. What point does the writer make about AI in the first paragraph?", "C",
         ["It is difficult to predict how quickly AI will progress.", "Much can be learned about the use of AI in chess machines.",
          "The future is unlikely to see limitations on the capabilities of AI.", "Experts disagree on which specialised tasks AI will be able to perform."],
         "Chuỗi đoạn 1: AI làm được những kỳ công → hiện mới là AI hẹp, làm việc chuyên biệt → nhiều chuyên gia tin giới hạn này rất tạm thời "
         "(`this restriction is very temporary`) → giữa thế kỷ có thể có AI làm được mọi việc như người. Giới hạn sẽ không kéo dài: C "
         "(`limitations` = `restriction`). A sai: người viết không bàn chuyện khó đoán; chính đoạn này đưa ra một mốc (`by mid-century`). "
         "B sai: cờ vua chỉ là một ví dụ. D sai: bài nói `many experts believe`, không nói các chuyên gia bất đồng."),
    abcd("Câu 15. What is the writer doing in the second paragraph?", "A",
         ["explaining why machines will be able to outperform humans", "describing the characteristics that humans and machines share",
          "giving information about the development of machine intelligence", "indicating which aspects of humans are the most advanced"],
         "Chuỗi đoạn 2: máy sẽ không bị những giới hạn vật lý của trí óc người → não chạy chậm, chỉ tốn điện bằng một bóng đèn, kích "
         "thước bị giới hạn → còn rất xa giới hạn của tư duy. Người viết đang giải thích vì sao máy sẽ vượt người: A. B sai: đoạn nói "
         "điểm khác, không nói điểm chung. C sai: đoạn không kể quá trình phát triển của máy. D sai: đoạn nói giới hạn của con người, "
         "không chọn ra mặt nào tiến bộ nhất."),
    abcd("Câu 16. Why does the writer mention the story of King Midas?", "B",
         ["to compare different visions of progress", "to illustrate that poorly defined objectives can go wrong",
          "to emphasise the need for cooperation", "to point out the financial advantages of a course of action"],
         "Câu ngay trước câu chuyện: AI càng mạnh, càng phải xác định mục tiêu của nó thật cẩn thận (`specify its goals with great care`). "
         "Vua Midas ước mọi thứ chạm vào hóa vàng, nhưng không định áp dụng cho bữa sáng: một mục tiêu nói không rõ dẫn tới hậu quả "
         "tai hại. Câu chuyện minh họa cho ý đó: B. Câu hỏi dạng «vì sao người viết nhắc tới» thường hỏi: ví dụ này minh họa cho ý nào "
         "ngay trước hoặc ngay sau nó? Ở đây là vế `Folklore is full of tales of people who ask for the wrong thing` và câu về việc nêu rõ "
         "mục tiêu. C (hợp tác) là ý của đoạn 10. D hấp dẫn vì có chữ vàng và chữ `profitable` ở câu trước, nhưng câu chuyện nói về một điều ước sai."),
    abcd("Câu 17. What challenge does the writer refer to in the fourth paragraph?", "D",
         ["encouraging humans to behave in a more principled way", "deciding which values we want AI to share with us",
          "creating a better world for all creatures on the planet", "ensuring AI is more human-friendly than we are ourselves"],
         "Chuỗi đoạn 4: cần AI thân thiện với con người → khó, vì chính con người còn xa mới thân thiện → nếu máy không làm tốt hơn hẳn "
         "chúng ta, ta sẽ gặp rắc rối lớn (`If superintelligent machines don't do a lot better than us`). Thách thức là làm cho AI tốt hơn "
         "chính con người: D. A sai: đoạn không bàn chuyện dạy con người cư xử tốt hơn. B là vấn đề của đoạn 6. C dùng lại chữ "
         "`creatures` và `the planet` của bài, nhưng ghép thành một ý bài không có."),
    abcd("Câu 18. What does the writer suggest about the future of AI in the fifth paragraph?", "C",
         ["The safety of machines will become a key issue.", "It is hard to know what impact machines will have on the world.",
          "Machines will be superior to humans in certain respects.", "Many humans will oppose machines having a wider role."],
         "Chuỗi đoạn 5: vì an toàn, muốn máy vượt người cả về đạo đức lẫn trí tuệ → máy sẽ đủ thông minh → máy sẽ tìm đường tới lẽ phải "
         "giỏi hơn chúng ta (`they'll be better than us at finding them`). Máy hơn người ở một số mặt: C. A sai: `for safety's sake` là an "
         "toàn của con người, không phải của máy. B sai: người viết nói rất chắc (`Luckily they'll be smart enough`). D là ý của đoạn 8."),
    abcd("Câu 19. Which of the following best summarises the writer's argument in the sixth paragraph?", "D",
         ["More intelligent machines will result in greater abuses of power.", "Machine learning will share very few features with human learning.",
          "There are a limited number of people with the knowledge to program machines.", "Human shortcomings will make creating the machines we need more difficult."],
         "Chuỗi đoạn 6: hai vấn đề → vấn đề khởi đầu: phải nói rõ cho máy biết cần tìm gì → khó, vì con người chia bè phái, mâu thuẫn về lý "
         "tưởng, thờ ơ trước nỗi khổ của người lạ (`This won't be easy, given that we are tribal creatures…`). Điểm yếu của con người làm "
         "việc tạo ra cỗ máy cần có khó hơn: D. Câu hỏi tóm tắt lập luận cần một ý bao cả đoạn; A, B, C không có trong đoạn."),
]

YN_QS = [
    ynng("Câu 20. Machines with the ability to make moral decisions may prevent us from promoting the interests of our communities.", "YES",
         "Chia cụm: (1) máy biết quyết định theo đạo đức → `Machines who are better than us at sticking to the moral high ground`; (2) có "
         "thể ngăn chúng ta → `may be expected to discourage`, `We might lose our freedom`; (3) ưu tiên lợi ích cộng đồng mình → `to "
         "discriminate in favour of our own communities`. Ba cụm đều khớp ở đoạn 7: YES."),
    ynng("Câu 21. Silicon police would need to exist in large numbers in order to be effective.", "NOT GIVEN",
         "Chia cụm: (1) cảnh sát silicon → có ở đoạn 8 (`ethical silicon police`); (2) cần số lượng lớn → bài không nói gì về số lượng; "
         "(3) để có hiệu quả → bài chỉ nói chúng có thể giỏi đến mức ta không nhận ra. Thiếu một cụm, không có ý ngược: NOT GIVEN. Đây là "
         "bẫy quen thuộc: giữ đúng một cụm từ của bài rồi ghép thêm một ý bài không có."),
    ynng("Câu 22. Many people are comfortable with the prospect of their independence being restricted by machines.", "NO",
         "Chia cụm: (1) nhiều người thấy thoải mái → đoạn 8: `few of us are likely to welcome such a future`, rất ít người đón nhận; (2) "
         "sự độc lập bị máy hạn chế → `ethical silicon police limiting our options`. Cụm (1) nói ngược với bài: NO."),
    ynng("Câu 23. If we want to ensure that machines act in our best interests, we all need to work together.", "YES",
         "Chia cụm: (1) muốn máy hành động vì lợi ích của ta → đoạn 10: `get them to act well for us`; (2) tất cả cần hợp tác → `it will "
         "require a cooperative spirit`. Cả hai cụm khớp: YES. `cooperative spirit` = `work together`."),
]

SUM_QS = [
    pick("Câu 24. Using AI in the UK health system: AI currently has a limited role in the way ( ) are allocated in the health service.", "C", "E",
         "Trước chỗ trống: `the way … are allocated`, cần một danh từ số nhiều, là thứ được phân bổ. Đoạn 9: `AI already has some input into how "
         "resources are used`: `some input` = `a limited role`, `how … are used` = `the way … are allocated`. Đáp án: C. available resources."),
    pick("Câu 25. However, such a change would result, for example, in certain ( ) not having their current level of …", "A", "D",
         "Sau `certain` cần một danh từ số nhiều chỉ người (họ `not having their current level of …`). Hai cụm chỉ người: medical practitioners "
         "và technology experts. Đoạn 9: `depriving some humans (e.g. senior doctors) of the control they presently enjoy`: bác sĩ là "
         "người làm nghề y. Đáp án: A. medical practitioners. F sai: bài không nói chuyên gia công nghệ mất gì."),
    pick("Câu 26. … not having their current level of ( ). It is therefore important that AI goals are appropriate so that discriminatory practices could be avoided.", "E", "F",
         "Sau `level of` thường là một danh từ chỉ mức độ của thứ họ đang có; ngữ pháp chưa loại hết, vì danh từ số nhiều cũng đứng "
         "được sau `level of`. Đoạn 9: `the control they presently enjoy`: quyền kiểm soát mà họ đang có = quyền hạn của người làm nghề. "
         "Đáp án: E. professional authority. C sai: bài nói bác sĩ mất quyền kiểm soát, không nói mất nguồn lực."),
]

SECTIONS: list[tuple] = []

DAY = {
    "title": "Living with artificial intelligence", "slug_title": "Living with artificial intelligence",
    "title_vi": "Đọc: Living with artificial intelligence",
    "goal": "Đọc hiểu trọn bài Living with artificial intelligence trước khi làm câu hỏi: tóm tắt từng đoạn để có bản đồ của bài, rồi trả lời 13 câu hỏi bằng việc hiểu bài: chọn đáp án theo ý của từng đoạn, kiểm Yes, No, Not Given theo từng cụm, điền tóm tắt bằng cách nhìn loại từ quanh chỗ trống.",
    "can": ["Tóm tắt mỗi đoạn thành một chuỗi từ khóa, rồi dùng bản đồ đó để tìm ngay đoạn chứa đáp án.",
            "Trả lời câu hỏi «vì sao người viết nhắc tới…» bằng ý mà ví dụ minh họa (thường ở câu ngay trước hoặc ngay sau).",
            "Kiểm câu Yes, No, Not Given theo từng cụm: No phải có ý ngược, Not Given là thiếu một cụm.",
            "Điền tóm tắt bằng danh sách cụm: đọc chữ quanh chỗ trống để biết cần danh từ số nhiều hay danh từ chỉ người; chỗ nào ngữ pháp chưa loại hết thì chọn bằng ý."],
    "ielts": "Bài đọc khoảng 900 từ, kiểu nghị luận, với ba dạng câu hỏi: trắc nghiệm theo từng đoạn, Yes / No / Not Given theo ý người viết, điền tóm tắt bằng danh sách cụm. Cả ba đều cần hiểu ý chính của từng đoạn.",
    "source": C18 + ", Reading Passage 2; từ vựng chọn từ bài đọc theo phương pháp của khóa học",
    "family": "Việc làm và công nghệ: sống cùng trí tuệ nhân tạo",
    "recognize": {"coexistence", "far-fetched"},
    "method": ("Cách đọc một bài nghị luận (làm ở hai buổi Đọc chủ động):\n"
               "• Đọc tiêu đề và phụ đề: phụ đề thường là câu hỏi mà cả bài trả lời.\n"
               "• Mỗi đoạn: tô từ khóa, bỏ ví dụ và chi tiết, nối thành chuỗi có mũi tên; nói ý chính.\n"
               "• Bản đồ của bài: câu hỏi gọi tên đoạn nào thì mở ngay chuỗi của đoạn đó.\n"
               "• Yes, No, Not Given: chia câu thành cụm, đối chiếu từng cụm; No phải có ý ngược, Not Given là thiếu một cụm.\n"
               "• Điền tóm tắt: đọc chữ quanh chỗ trống để biết cần loại từ gì, rồi mới đọc danh sách.\n"
               "• Làm xong: đếm câu sai, xem bước nào làm hỏng."),
    "editor": ("Bài đọc, câu hỏi và đáp án theo Cambridge IELTS 18, Test 2, Reading Passage 2 (trang 43–47, đáp án trang 122). Phương pháp "
               "theo Buổi 6 của khóa học (chặng 5–6) và cách tóm tắt đoạn của Buổi 4, dạy trên bài này theo docs/WEEK3_PLAN.md. Đoạn "
               "được đánh số 1–11; câu 24–26 mỗi câu cho năm trong sáu cụm (giữ chữ cái A–F của sách)."),
    "book": [("Cambridge IELTS 18", "43–47", "Bài đọc Living with artificial intelligence, câu 14–26 (trong app: trắc nghiệm, Yes / No / Not Given, điền tóm tắt)", 13, 20)],
    "sittings": [
        ("Từ của bài · đoạn 1 đến 5", [
            ("accomplishment", "N", "thành tựu, việc làm được (= achievement)", "Winning the award was a great accomplishment.", "Giành giải thưởng là một thành tựu lớn."),
            ("restriction", "N", "sự giới hạn, hạn chế (= limit)", "There are no restrictions on what you can study.", "Không có giới hạn nào về việc bạn có thể học gì."),
            ("tackle", "V", "giải quyết, xử lý (một việc khó)", "We need new ideas to tackle unemployment.", "Chúng ta cần ý tưởng mới để giải quyết nạn thất nghiệp."),
            ("coexistence", "N", "sự cùng tồn tại, chung sống", "Peaceful coexistence is possible.", "Chung sống hòa bình là điều có thể."),
            ("specify", "V", "nêu rõ, xác định cụ thể", "Please specify the date of your arrival.", "Vui lòng nêu rõ ngày bạn đến."),
            ("align", "V", "làm cho khớp, cùng hướng (be aligned with)", "Our goals are aligned with the company's values.", "Mục tiêu của chúng tôi phù hợp với các giá trị của công ty."),
            ("amplify", "V", "khuếch đại, làm tăng thêm", "Social media can amplify bad news.", "Mạng xã hội có thể khuếch đại tin xấu."),
            ("steer", "V", "lái, dẫn dắt (theo một hướng)", "A good teacher steers students in the right direction.", "Một giáo viên giỏi dẫn dắt học sinh đi đúng hướng."),
        ]),
        ("Từ của bài · đoạn 6 đến 11", [
            ("autonomy", "N", "quyền tự chủ, sự tự quyết", "Workers want more autonomy in their jobs.", "Người lao động muốn được tự chủ hơn trong công việc."),
            ("sacrifice", "V", "hy sinh, đánh đổi", "She sacrificed her free time to finish the project.", "Cô ấy hy sinh thời gian rảnh để hoàn thành dự án."),
            ("take for granted", "X", "coi là đương nhiên", "We often take clean water for granted.", "Chúng ta thường coi nước sạch là điều đương nhiên."),
            ("far-fetched", "A", "khó tin, xa vời", "The idea sounded far-fetched at first.", "Lúc đầu ý tưởng đó nghe có vẻ xa vời."),
            ("input", "N", "sự đóng góp, phần tham gia (ý kiến, công sức)", "Thank you for your input at the meeting.", "Cảm ơn bạn đã đóng góp ý kiến trong cuộc họp."),
            ("deprive", "V", "tước đi, lấy mất (deprive somebody of something)", "Long working hours deprive people of sleep.", "Làm việc quá nhiều giờ khiến người ta thiếu ngủ."),
            ("set aside", "X", "gạt sang một bên; dành riêng ra", "Let's set aside our differences and work together.", "Hãy gác lại những bất đồng và cùng nhau làm việc."),
            ("self-interest", "N", "lợi ích riêng", "He acted out of self-interest.", "Anh ấy hành động vì lợi ích riêng."),
        ]),
    ],
    "passages": [
        {"id": "P1", "title": "Câu 14–19 · chọn đáp án",
         "instr": ("Chọn đáp án đúng. Năm trong sáu câu gọi tên một đoạn (đoạn được đánh số 1–11), câu còn lại hỏi về một ví dụ: mở chuỗi từ khóa của đoạn đó, nói ý chính, "
                   "rồi mới đọc các phương án. Loại phương án nói ý của một đoạn khác, hoặc ghép chữ của bài thành một ý bài không có."),
         "text": TEXT, "qs": MC_QS},
        {"id": "P2", "title": "Câu 20–23 · Yes, No, Not Given",
         "instr": ("Câu nhận định có khớp với ý của người viết không? YES: khớp; NO: trái với ý người viết; NOT GIVEN: không biết người viết "
                   "nghĩ gì. Chia câu thành cụm, đối chiếu từng cụm: NO phải có ý ngược trong bài, NOT GIVEN là có một cụm bài không nói tới."),
         "text": TEXT, "qs": YN_QS},
        {"id": "P3", "title": "Câu 24–26 · hoàn thành tóm tắt",
         "instr": ("Tóm tắt Using AI in the UK health system có ba chỗ trống, chọn cụm đúng trong danh sách A–F (mỗi câu cho năm cụm). Trước "
                   "khi đọc danh sách, nhìn chữ quanh chỗ trống: cần danh từ số nhiều, danh từ chỉ người, hay danh từ không đếm được?"),
         "text": TEXT, "qs": SUM_QS},
    ],
    "my": [
        {"vi": "Đọc lại đoạn 3 đến 6. Với mỗi đoạn, viết một chuỗi từ khóa nối bằng mũi tên: bỏ ví dụ và chi tiết, chỉ giữ ý chính.",
         "en": "Write one keyword chain for each of paragraphs 3, 4, 5 and 6, using arrows.",
         "model": "3: machines design machines -> progress faster -> goals need great care. 4: need human-friendly AI -> we are not -> machines must do better. 5: machines more ethical -> smart enough -> lead us. 6: two problems -> getting started: say clearly what to find -> hard, we disagree."},
        {"vi": "Viết chuỗi từ khóa cho đoạn 7 đến 11, rồi một câu trả lời câu hỏi của phụ đề (không quá 25 từ).",
         "en": "Write keyword chains for paragraphs 7 to 11, then one sentence that answers the question in the subtitle.",
         "model": "7: destination -> lose autonomy. 8: losing bad freedoms can be good -> but few want AI police. 9: already used in health service -> efficient but doctors lose control. 10: need cooperation. 11: intelligence + morals together -> careful. Answer: Probably yes; if machines get general intelligence, they will need moral authority, so we must choose their goals carefully."},
    ],
}
