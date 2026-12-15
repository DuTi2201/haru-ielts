"""Week 4 · Day 6 (build day 46): reading "An ideal city" (Cambridge IELTS 18, Test 2, Reading Passage 3,
questions 27-40).

Method: docs/WEEK4_PLAN.md, day 6. True / False / Not Given (27-33) checked chunk by chunk against the sentence of the
passage, with the three Not Given traps of this passage named (a number of the passage tied to an idea it does not
state, a comparison the passage never makes, place names kept with an event it never reports); summary completion,
ONE WORD ONLY (34-40): guess the word type from the words round the gap before looking in the passage; the articles of
the passage explained sentence by sentence (decades, centuries, periods, rivers, continents, abstract nouns, the + N
specified by context). Week 3's keyword chains and map of the passage are kept.
The paragraphs are numbered 1-11 (the book does not letter them).
Key (checked against the passage; the key page was not in the copy read): 27 NOT GIVEN 28 NOT GIVEN 29 TRUE 30 FALSE
31 TRUE 32 NOT GIVEN 33 FALSE 34 transport 35 staircases 36 engineering 37 rule 38 Roman 39 Paris 40 outwards.
The articles section (W6M) takes eleven sentences of the passage with one article taken out; the five sentences the
lecture explains (lecture_w4d6.READ_2) are not among them.
"""
from __future__ import annotations

C18 = "Cambridge IELTS 18, Test 2"

TITLE = "An ideal city"
SUBTITLE = "Leonardo da Vinci's ideal city was centuries ahead of its time"
PARAS = {
    "1": ("The word 'genius' is universally associated with the name of Leonardo da Vinci. A true Renaissance man, he embodied "
          "scientific spirit, artistic talent and humanist sensibilities. Five hundred years have passed since Leonardo died in his "
          "home at Château du Clos Lucé, outside Tours, France. Yet far from fading into insignificance, his thinking has carried "
          "down the centuries and still surprises today."),
    "2": ("The Renaissance marked the transition from the 15th century to modernity and took place after the spread of the plague "
          "in the 14th century, which caused a global crisis resulting in some 200 million deaths across Europe and Asia. Today, "
          "the world is on the cusp of a climate crisis, which is predicted to cause widespread displacement, extinctions and death, "
          "if left unaddressed. Then, as now, radical solutions were called for to revolutionise the way people lived and safeguard "
          "humanity against catastrophe."),
    "3": ("Around 1486 – after a pestilence that killed half the population in Milan, Italy – Leonardo turned his thoughts to urban "
          "planning problems. Following a typical Renaissance trend, he began to work on an 'ideal city' project, which – due to "
          "its excessive costs – would remain unfulfilled. Yet given that unsustainable urban models are a key cause of global "
          "climate change today, it's only natural to wonder how Leonardo might have changed the shape of modern cities."),
    "4": ("Although the Renaissance is renowned as an era of incredible progress in art and architecture, it is rarely noted that "
          "the 15th century also marked the birth of urbanism as a true academic discipline. The rigour and method behind the "
          "conscious conception of a city had been largely missing in Western thought until the moment when prominent Renaissance "
          "men pushed forward large-scale urban projects in Italy, such as the reconfiguration of the town of Pienza and the "
          "expansion of the city of Ferrara. These works surely inspired Leonardo's decision to rethink the design of medieval "
          "cities, with their winding and overcrowded streets and with houses piled against one another."),
    "5": ("It is not easy to identify a coordinated vision of Leonardo's ideal city because of his disordered way of working with "
          "notes and sketches. But from the largest collection of Leonardo's papers ever assembled, a series of innovative thoughts "
          "can be reconstructed regarding the foundation of a new city along the Ticino River, which runs from Switzerland into "
          "Italy and is 248 kilometres long. He designed the city for the easy transport of goods and clean urban spaces, and he "
          "wanted a comfortable and spacious city, with well-ordered streets and architecture. He recommended 'high, strong walls', "
          "with 'towers and battlements of all necessary and pleasant beauty'."),
    "6": ("His plans for a modern and 'rational' city were consistent with Renaissance ideals. But, in keeping with his "
          "personality, Leonardo included several innovations in his urban design."),
    "7": ("Leonardo wanted the city to be built on several levels, linked with vertical outdoor staircases. This design can be "
          "seen in some of today's high-rise buildings but was unconventional at the time. Indeed, this idea of taking full "
          "advantage of the interior spaces wasn't implemented until the 1920s and 1930s, with the birth of the Modernist movement."),
    "8": ("While in the upper layers of the city, people could walk undisturbed between elegant palaces and streets, the lower "
          "layer was the place for services, trade, transport and industry. But the true originality of Leonardo's vision was its "
          "fusion of architecture and engineering. Leonardo designed extensive hydraulic plants to create artificial canals "
          "throughout the city. The canals, regulated by clocks and basins, were supposed to make it easier for boats to navigate "
          "inland."),
    "9": ("Leonardo also thought that the width of the streets ought to match the average height of the adjacent houses: a rule "
          "still followed in many contemporary cities across Italy, to allow access to sun and reduce the risk of damage from "
          "earthquakes."),
    "10": ("Although some of these features existed in Roman cities, before Leonardo's drawings there had never been a multi-level, "
           "compact modern city which was thoroughly technically conceived. Indeed, it wasn't until the 19th century that some of "
           "his ideas were applied. For example, the subdivision of the city by function – with services and infrastructures "
           "located in the lower levels and wide and well-ventilated boulevards and walkways above for residents – is an idea that "
           "can be found in Georges-Eugène Haussmann's renovation of Paris under Emperor Napoleon III between 1853 and 1870."),
    "11": ("Today, Leonardo's ideas are not simply valid, they actually suggest a way forward for urban planning. Many scholars "
           "think that the compact city, built upwards instead of outwards, integrated with nature (especially water systems), "
           "with efficient transport infrastructure, could help modern cities become more efficient and sustainable. This is yet "
           "another reason why Leonardo was aligned so closely with modern urban planning and centuries ahead of his time."),
}
TEXT = f"{TITLE}\n{SUBTITLE}\n" + "\n".join(f"{k}  {v}" for k, v in PARAS.items())

TFNG = ["True", "False", "Not Given"]


def tfng(prompt: str, right: str, why: str):
    return (prompt, [right] + [t for t in TFNG if t != right], why, list(TFNG))


TF_QS = [
    tfng("Câu 27. People first referred to Leonardo da Vinci as a genius 500 years ago.", "Not Given",
         "Chia cụm: (1) gọi Leonardo là thiên tài → đoạn 1 có: `The word 'genius' is universally associated with the name of "
         "Leonardo`; (2) lần đầu tiên, 500 năm trước → con số có trong bài, nhưng gắn với việc khác: `Five hundred years have passed "
         "since Leonardo died`. Bài không nói người ta bắt đầu gọi ông là thiên tài từ khi nào. Không có ý ngược, chỉ thiếu cụm "
         "«lần đầu, khi nào»: Not Given. Bẫy: một con số của bài được gắn vào một ý bài không có."),
    tfng("Câu 28. The current climate crisis is predicted to cause more deaths than the plague.", "Not Given",
         "Chia cụm: (1) khủng hoảng khí hậu được dự báo gây chết chóc → đoạn 2 có: `predicted to cause widespread displacement, "
         "extinctions and death`; (2) nhiều hơn dịch hạch → dịch hạch có con số (`some 200 million deaths`), khủng hoảng khí hậu "
         "thì không. Bài đặt hai cuộc khủng hoảng cạnh nhau nhưng không so sánh số người chết. Phép so sánh `more … than` là cụm bài "
         "không có, và bài cũng không nói ngược lại: Not Given, không phải False."),
    tfng("Câu 29. Some of the challenges we face today can be compared to those of earlier times.", "True",
         "Chia cụm: (1) thách thức hôm nay → đoạn 2: `Today, the world is on the cusp of a climate crisis`; (2) so được với thời "
         "trước → `Then, as now, radical solutions were called for`. `Then, as now` (khi đó cũng như bây giờ) chính là phép so sánh "
         "giữa khủng hoảng dịch hạch và khủng hoảng khí hậu. Hai cụm đều khớp: True."),
    tfng("Câu 30. Leonardo da Vinci's 'ideal city' was constructed in the 15th century.", "False",
         "Chia cụm: (1) thành phố lý tưởng của Leonardo → đoạn 3: `an 'ideal city' project`; (2) đã được xây → `which – due to its "
         "excessive costs – would remain unfulfilled`: vì chi phí quá cao, dự án không bao giờ thành hiện thực. Cụm (2) bị bài nói "
         "ngược: False. Mốc thế kỷ 15 có trong bài, nhưng chỉ để nói thời Phục Hưng."),
    tfng("Câu 31. Poor town planning is a major contributor to climate change.", "True",
         "Chia cụm: (1) quy hoạch đô thị kém → đoạn 3: `unsustainable urban models` (mô hình đô thị không bền vững); (2) là nguyên "
         "nhân lớn của biến đổi khí hậu → `are a key cause of global climate change today`. `key cause` = `major contributor`. Hai cụm "
         "khớp, dù chữ khác hẳn: True."),
    tfng("Câu 32. In Renaissance times, local people fought against the changes to Pienza and Ferrara.", "Not Given",
         "Chia cụm: (1) thay đổi ở Pienza và Ferrara thời Phục Hưng → đoạn 4 có: `the reconfiguration of the town of Pienza and the "
         "expansion of the city of Ferrara`; (2) người dân phản đối → bài không nói gì về người dân, chỉ nói các dự án này truyền "
         "cảm hứng cho Leonardo. Thiếu một cụm: Not Given. Bẫy: giữ nguyên hai tên riêng của bài rồi ghép thêm một việc bài không kể."),
    tfng("Câu 33. Leonardo da Vinci kept a neat, organised record of his designs.", "False",
         "Chia cụm: (1) Leonardo ghi lại các thiết kế → đoạn 5: `notes and sketches`; (2) gọn gàng, ngăn nắp → `his disordered way "
         "of working`: cách làm việc lộn xộn. Bài còn nói vì thế khó nhận ra một tầm nhìn thống nhất. `disordered` ngược với "
         "`organised`: False."),
]

SECTIONS: list[tuple] = [
    (46, "W6S", C18 + " · câu 34–40", "Tóm tắt: thành phố lý tưởng",
     "Điền MỘT TỪ lấy từ bài đọc An ideal city vào mỗi chỗ trống. Trước khi tìm trong bài, đọc chữ quanh chỗ trống để đoán "
     "loại từ: danh từ số ít, danh từ số nhiều, tính từ hay trạng từ. Tìm đoạn có ý của câu, rồi chép đúng một từ, đúng chính tả.", "typed", [
        "This was to provide better ( ㉠ ) for trade and a less polluted environment. | transport;Transport | Trước chỗ trống là tính "
        "từ `better`, sau là `for trade`: cần một danh từ. Đoạn 5: `He designed the city for the easy transport of goods and clean "
        "urban spaces`. `easy transport of goods` = `better … for trade`, `clean urban spaces` = `a less polluted environment`. "
        "Đề chỉ cho một từ, nên không gõ `goods`.",
        "They included features that can be seen in some tower blocks today, such as ( ㉠ ) on the exterior of a building. | "
        "staircases;Staircases | Sau `such as` là ví dụ cho `features`: cần danh từ, thường ở số nhiều. Đoạn 7: `linked with vertical "
        "outdoor staircases. This design can be seen in some of today's high-rise buildings`. `outdoor` = `on the exterior`, "
        "`high-rise buildings` = `tower blocks`. Chỉ một từ: `staircases`, giữ `-s` của số nhiều.",
        "His expertise in ( ㉠ ) was evident in his plans for artificial canals within his ideal city. | engineering;Engineering | "
        "Sau `expertise in` cần danh từ chỉ một lĩnh vực. Câu trước của tóm tắt nói ông không chỉ là kiến trúc sư. Đoạn 8: `its "
        "fusion of architecture and engineering. Leonardo designed extensive hydraulic plants to create artificial canals`. "
        "Kiến trúc đã được nhắc, lĩnh vực còn lại là kỹ thuật: `engineering`.",
        "The design of many cities in Italy today follows this ( ㉠ ). | rule;Rule | Sau `this` cần một danh từ số ít. Đoạn 9: "
        "`a rule still followed in many contemporary cities across Italy`. `contemporary` = `today`, `still followed` = `follows`.",
        "While some cities from ( ㉠ ) times have aspects that can also be found in Leonardo's designs, his ideas weren't put into "
        "practice until long after his death. | Roman;roman | Giữa `from` và `times` cần một tính từ chỉ thời đại. Đoạn 10: `some of "
        "these features existed in Roman cities`. Viết hoa `Roman` là đúng chính tả, vì tính từ này đi từ một tên riêng.",
        "( ㉠ ) is one example of a city that was redesigned in the 19th century in the way that Leonardo had envisaged. | Paris;paris | "
        "Chỗ trống là chủ ngữ, `one example of a city`: cần tên một thành phố. Đoạn 10: `it wasn't until the 19th century that some "
        "of his ideas were applied`, rồi ví dụ `Haussmann's renovation of Paris`. Tên thành phố viết hoa.",
        "His ideas are also relevant to today's world, where building ( ㉠ ) no longer seems to be the best approach. | outwards;Outwards | "
        "Sau động từ `building` cần một trạng từ chỉ hướng xây. Đoạn 11: `the compact city, built upwards instead of outwards`. "
        "`instead of outwards` = xây ra xung quanh không còn là cách tốt nhất. Không gõ `upwards`: đó là hướng bài khuyên.",
    ]),
    (46, "W6M", C18 + " · bài đọc", "Mạo từ trong bài đọc",
     "Mỗi câu lấy từ bài đọc An ideal city, bỏ đi một mạo từ. Chọn a, an, the, hoặc «không cần từ» nếu chỗ đó không có mạo từ. "
     "Hỏi theo thứ tự: danh từ đếm được hay không, số ít hay số nhiều, người đọc đã biết là cái nào chưa, có thuộc nhóm luôn "
     "đi với the hay luôn không mạo từ không.", "choice", [
        "The word 'genius' is universally associated with ( ) name of Leonardo da Vinci. | the | a | không cần từ | `name` được xác "
        "định ngay bởi cụm `of Leonardo da Vinci`: tên của một người cụ thể, người đọc biết là tên nào. Mẫu the + danh từ + of …",
        "Following a typical Renaissance trend, he began to work on ( ) 'ideal city' project. | an | a | the | Nhắc lần đầu, một dự "
        "án trong nhiều dự án: mạo từ không xác định. Chọn a hay an theo âm đầu của từ đứng ngay sau, ở đây là `ideal` /aɪ/, một "
        "nguyên âm: `an`. Không xét chữ `project`.",
        "The Renaissance took place after the spread of the plague in the 14th century, which caused ( ) global crisis. | a | the | "
        "không cần từ | Nhắc lần đầu một cuộc khủng hoảng, danh từ đếm được số ít, người đọc chưa biết là cuộc nào: `a`. `global` "
        "bắt đầu bằng phụ âm /ɡ/, nên không dùng `an`.",
        "Radical solutions were called for to revolutionise the way people lived and safeguard ( ) humanity against catastrophe. | "
        "không cần từ | the | a | `humanity` (nhân loại, lòng nhân đạo) là danh từ trừu tượng, không đếm được, dùng theo nghĩa chung: "
        "không mạo từ.",
        "But the true originality of Leonardo's vision was its fusion of ( ) architecture and engineering. | không cần từ | the | an | "
        "Hai ngành học được nói chung, đều không đếm được: không mạo từ. `an` sai vì danh từ không đếm được không đi với a, an.",
        "While in the upper layers of the city, people could walk undisturbed between elegant palaces and streets, ( ) lower layer "
        "was the place for services, trade, transport and industry. | the | a | không cần từ | Vế trước đã nói tới các tầng trên "
        "của thành phố. Tầng dưới là tầng cụ thể của chính thành phố đó, người đọc biết là tầng nào: `the`.",
        "Leonardo designed extensive hydraulic plants to create ( ) artificial canals throughout the city. | không cần từ | the | an | "
        "Danh từ số nhiều, nhắc lần đầu: không mạo từ (số nhiều không đi với a, an). Câu ngay sau mới viết `The canals`: nhắc lần "
        "hai thì dùng `the`.",
        "Leonardo also thought that ( ) width of the streets ought to match the average height of the adjacent houses. | the | a | "
        "không cần từ | Chiều rộng của chính những con phố đó, xác định bằng `of the streets`: the + danh từ + of …",
        "Indeed, this idea wasn't implemented until the 1920s and 1930s, with the birth of ( ) Modernist movement. | the | a | "
        "không cần từ | Tên một phong trào, một trào lưu trong lịch sử: luôn có `the`, giống `the Renaissance`.",
        "Indeed, it wasn't until ( ) 19th century that some of his ideas were applied. | the | a | không cần từ | Thế kỷ viết bằng "
        "số thứ tự luôn đi với `the`: the 19th century. Số thứ tự chỉ một cái duy nhất trong dãy.",
        "This idea can be found in Haussmann's renovation of ( ) Paris between 1853 and 1870. | không cần từ | the | a | Tên thành phố "
        "không có mạo từ: Paris, Milan, Tours. Khác với tên sông, luôn có `the`.",
    ]),
]

DAY = {
    "title": "An ideal city", "slug_title": "An ideal city",
    "title_vi": "Đọc: An ideal city",
    "goal": "Đọc hiểu trọn bài An ideal city trước khi làm câu hỏi: tóm tắt từng đoạn, kiểm True, False, Not Given theo từng cụm, đoán loại từ trước khi điền tóm tắt một từ, rồi giải thích được mạo từ trong các câu của bài.",
    "can": ["Tóm tắt mỗi đoạn thành chuỗi từ khóa và dùng bản đồ đó để tìm câu có đáp án.",
            "Kiểm câu True, False, Not Given theo từng cụm: False phải có ý ngược, Not Given là thiếu một cụm.",
            "Nhận ra ba bẫy Not Given: con số của bài gắn với ý khác, phép so sánh bài không có, tên riêng ghép với việc bài không kể.",
            "Đoán loại từ từ chữ quanh chỗ trống trước khi điền một từ của bài.",
            "Giải thích mạo từ trong bài: thập kỷ, thế kỷ, thời kỳ, tên sông có the; châu lục, thành phố, danh từ trừu tượng nói chung thì không."],
    "ielts": "Bài đọc thứ ba, khoảng 850 từ, với True / False / Not Given và điền tóm tắt chỉ một từ: hai dạng hỏi thông tin thật, cần đối chiếu từng cụm và chép đúng một từ của bài.",
    "source": C18 + ", Reading Passage 3; từ vựng chọn từ bài đọc theo phương pháp của khóa học",
    "family": "Đô thị và giao thông: thành phố lý tưởng",
    "recognize": {"embody", "subdivision"},
    "method": ("Cách đọc bài và làm câu hỏi (học ở hai buổi Đọc chủ động):\n"
               "• Đọc tiêu đề và phụ đề: phụ đề nói trước ý của cả bài.\n"
               "• Mỗi đoạn: tô từ khóa, bỏ ví dụ và chi tiết, nối thành chuỗi có mũi tên.\n"
               "• True, False, Not Given: chia câu thành cụm, đối chiếu từng cụm; False phải có ý ngược, Not Given là thiếu một cụm.\n"
               "• Cẩn thận khi câu giữ một con số, một tên riêng của bài, hay thêm một phép so sánh.\n"
               "• Điền một từ: đoán loại từ trước, chép đúng một từ, đúng chính tả.\n"
               "• Làm xong: đếm câu sai, xem bước nào làm hỏng."),
    "editor": ("Bài đọc và câu hỏi theo Cambridge IELTS 18, Test 2, Reading Passage 3 (câu 27–40). Bản sách đọc được không có trang "
               "đáp án; đáp án đã được đối chiếu với bài đọc: 27 NG, 28 NG, 29 T, 30 F, 31 T, 32 NG, 33 F, 34 transport, 35 staircases, "
               "36 engineering, 37 rule, 38 Roman, 39 Paris, 40 outwards. Phương pháp theo docs/WEEK4_PLAN.md, ngày 6. Đoạn được đánh "
               "số 1–11."),
    "book": [("Cambridge IELTS 18", "48–51", "Bài đọc An ideal city, câu 27–40 (trong app: True / False / Not Given, điền tóm tắt một từ) và mười một câu mạo từ của bài", 25, 30)],
    "sittings": [
        ("Từ của bài · đoạn 1 đến 4", [
            ("embody", "V", "là hiện thân của, thể hiện trọn (một ý, một phẩm chất)", "For many people, she embodies the spirit of the city.", "Với nhiều người, bà là hiện thân của tinh thần thành phố."),
            ("transition", "N", "sự chuyển tiếp, chuyển đổi (từ cái này sang cái khác)", "The transition from school to university can be difficult.", "Bước chuyển từ trường phổ thông lên đại học có thể khó khăn."),
            ("displacement", "N", "sự phải rời bỏ nơi ở, di dời", "Floods have caused the displacement of thousands of families.", "Lũ lụt đã khiến hàng nghìn gia đình phải rời bỏ nhà cửa."),
            ("extinction", "N", "sự tuyệt chủng", "Many animals are in danger of extinction.", "Nhiều loài động vật có nguy cơ tuyệt chủng."),
            ("safeguard", "V", "bảo vệ, che chắn (khỏi mối nguy)", "New laws are needed to safeguard children online.", "Cần có luật mới để bảo vệ trẻ em trên mạng."),
            ("catastrophe", "N", "thảm họa", "The oil spill was an environmental catastrophe.", "Vụ tràn dầu là một thảm họa môi trường."),
            ("excessive", "A", "quá mức, quá nhiều", "Excessive screen time can harm your eyes.", "Dùng màn hình quá nhiều có thể hại mắt."),
            ("renowned", "A", "nổi tiếng, lừng danh (renowned for something)", "The city is renowned for its old bridges.", "Thành phố nổi tiếng với những cây cầu cổ."),
        ]),
        ("Từ của bài · đoạn 4 đến 11", [
            ("discipline", "N", "ngành học, bộ môn; cũng là kỷ luật", "Economics is a relatively young discipline.", "Kinh tế học là một ngành học còn khá trẻ."),
            ("assemble", "V", "tập hợp, gom lại; lắp ráp", "The museum has assembled a large collection of maps.", "Bảo tàng đã tập hợp được một bộ sưu tập bản đồ lớn."),
            ("implement", "V", "thực hiện, đưa vào thực tế (một kế hoạch, ý tưởng)", "The city plans to implement the new transport policy next year.", "Thành phố dự định thực hiện chính sách giao thông mới vào năm sau."),
            ("integrate", "V", "hòa nhập, kết hợp thành một khối (integrate A with/into B)", "The new park is well integrated with the river.", "Công viên mới gắn kết rất tốt với dòng sông."),
            ("subdivision", "N", "sự chia nhỏ, phân chia ra các phần", "The subdivision of the land into small plots took years.", "Việc chia mảnh đất thành những lô nhỏ mất nhiều năm."),
            ("renovation", "N", "sự cải tạo, tu sửa (nhà cửa, công trình)", "The renovation of the old station cost millions.", "Việc cải tạo nhà ga cũ tốn hàng triệu."),
            ("contemporary", "A", "đương đại, ngày nay; cũng là cùng thời", "Contemporary cities face very different problems.", "Các thành phố ngày nay đối mặt với những vấn đề rất khác."),
            ("sustainable", "A", "bền vững", "We need a more sustainable way of living.", "Chúng ta cần một lối sống bền vững hơn."),
        ]),
    ],
    "passages": [
        {"id": "P1", "title": "Câu 27–33 · True, False, Not Given",
         "instr": ("Câu nhận định có khớp với thông tin trong bài không? TRUE: khớp; FALSE: trái với thông tin của bài; NOT GIVEN: bài "
                   "không có thông tin này. Chia câu thành cụm, đối chiếu từng cụm: FALSE phải có ý ngược trong bài, NOT GIVEN là có "
                   "một cụm bài không nói tới. Các câu đi theo thứ tự của bài."),
         "text": TEXT, "qs": TF_QS},
    ],
    "my": [
        {"vi": "Đọc lại đoạn 3 đến 6. Với mỗi đoạn, viết một chuỗi từ khóa nối bằng mũi tên: bỏ ví dụ và chi tiết, chỉ giữ ý chính.",
         "en": "Write one keyword chain for each of paragraphs 3, 4, 5 and 6, using arrows.",
         "model": "3: after plague -> ideal city project -> too costly, never built -> bad cities cause climate change today. 4: Renaissance -> birth of urbanism -> big projects -> inspired Leonardo to rethink crowded medieval cities. 5: notes disordered -> but plan can be rebuilt -> city by a river -> easy transport, clean, spacious. 6: plans fit the ideals of the time -> but some innovations."},
        {"vi": "Viết chuỗi từ khóa cho đoạn 7 đến 11, rồi một câu nói vì sao phụ đề gọi thành phố của Leonardo là đi trước thời đại (không quá 25 từ).",
         "en": "Write keyword chains for paragraphs 7 to 11, then one sentence that explains why the city was 'ahead of its time'.",
         "model": "7: several levels, outdoor stairs -> unusual then -> used only in the 20th century. 8: upper level for people, lower for trade -> canals for boats. 9: street width = house height -> still used. 10: some ideas used centuries later, as in Paris. 11: compact, green, good transport -> model for today. Answer: His city used ideas, such as many levels and canals, that other cities only adopted hundreds of years later."},
    ],
}
