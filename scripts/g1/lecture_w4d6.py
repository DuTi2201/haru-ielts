"""Week 4 · Day 6 (build day 46): reading "An ideal city". Four lectures written by hand
(lesson_audio.build_authored_lecture): two reading-method lectures and two short vocabulary sittings with the words of
the passage. vocab_day() gives the two vocabulary sittings their lecture (reshape); finish() then builds the order of
the day: read actively (title and subtitle, paragraphs 1-2, the linking words; the learner does 3-6), the words, the
question types and the articles of the passage (the learner does 7-11), and only then the questions: True / False /
Not Given 27-33, the one-word summary 34-40 and the eleven article items.

Sources: docs/WEEK4_PLAN.md, day 6: True / False / Not Given checked chunk by chunk, with the Not Given traps of this
passage (a number of the passage tied to an idea it does not state, a comparison it never makes, place names kept with
an event it never reports); ONE WORD ONLY summaries: guess the word type from the words round the gap (better ___ for
trade: a noun; ___ times: an adjective) before looking in the passage; the articles of five sentences of the passage
(decades, centuries, the Renaissance, rivers, continents, abstract nouns) explained one by one. Week 3's keyword
chains and map of the passage are kept. The demonstration statements of lecture 2 are written for the lecture and are
not the book's questions 27-33; the articles section uses other sentences of the passage than the five explained here.
No teacher, book or page is named on the slides or in the narration.

Pronunciations: Oxford Learner's Dictionaries, British English, as given by the dictionary for these headwords
(the dictionary page could not be opened from this session on 2026-12-14; to be read once more before release).
"""
import re

PRON = {
    "embody": "/ɪmˈbɒdi/",
    "transition": "/trænˈzɪʃn/",
    "displacement": "/dɪsˈpleɪsmənt/",
    "extinction": "/ɪkˈstɪŋkʃn/",
    "safeguard": "/ˈseɪfɡɑːd/",
    "catastrophe": "/kəˈtæstrəfi/",
    "excessive": "/ɪkˈsesɪv/",
    "renowned": "/rɪˈnaʊnd/",
    "discipline": "/ˈdɪsəplɪn/",
    "assemble": "/əˈsembl/",
    "implement": "/ˈɪmplɪment/",
    "integrate": "/ˈɪntɪɡreɪt/",
    "subdivision": "/ˈsʌbdɪvɪʒn/",
    "renovation": "/ˌrenəˈveɪʃn/",
    "contemporary": "/kənˈtemprəri/",
    "sustainable": "/səˈsteɪnəbl/",
}

NOTES = {
    "embody": "embody an idea, a spirit: là hiện thân của nó. Danh từ: embodiment. Chỉ cần nhận ra khi đọc.",
    "transition": "the transition from A to B: bước chuyển từ A sang B. Động từ: make the transition.",
    "displacement": "displace là đẩy ra khỏi chỗ cũ; displacement là việc người dân phải rời nơi ở (vì chiến tranh, thiên tai).",
    "extinction": "extinct (tính từ) là đã tuyệt chủng; extinction là sự tuyệt chủng: be in danger of extinction.",
    "safeguard": "safeguard something against/from something: bảo vệ khỏi. Trang trọng hơn protect.",
    "catastrophe": "Thảm họa rất lớn. Tính từ: catastrophic. Nhấn âm thứ hai: ca-TAS-tro-phe.",
    "excessive": "excess là phần thừa; excessive là quá mức: excessive costs, excessive use.",
    "renowned": "be renowned for something = be famous for something, nhưng trang trọng hơn.",
    "discipline": "Hai nghĩa: kỷ luật; ngành học (an academic discipline). Trong bài là nghĩa ngành học.",
    "assemble": "assemble a collection, a team: gom lại; assemble furniture: lắp ráp. Danh từ: assembly.",
    "implement": "implement a plan, a policy, an idea: đưa vào thực hiện. Danh từ: implementation.",
    "integrate": "integrate A with/into B: kết hợp, hòa vào. Danh từ: integration.",
    "subdivision": "sub- là nhỏ hơn, bên dưới; division là sự chia. Chỉ cần nhận ra khi đọc.",
    "renovation": "renovate là cải tạo nhà cửa, công trình cũ; renovation là việc cải tạo đó.",
    "contemporary": "Hai nghĩa: ngày nay (contemporary art); cùng thời với (contemporary with Leonardo).",
    "sustainable": "sustainable development, sustainable cities: bền vững. Trái nghĩa: unsustainable (cả hai có trong bài).",
}


def segs(text: str) -> list[dict]:
    """'[[keep]]' lights up, '{{drop}}' is struck through; the rest is plain text (as in lecture_w3d6)."""
    out = []
    for m in re.finditer(r"\[\[(.+?)\]\]|\{\{(.+?)\}\}|([^\[{]+)", text):
        if m.group(1):
            out.append({"t": m.group(1), "k": "k"})
        elif m.group(2):
            out.append({"t": m.group(2), "k": "d"})
        else:
            out.append({"t": m.group(3)})
    return out


MARK = {
    "1": ("The word [['genius' is universally associated with]] the name of [[Leonardo da Vinci]]. A [[true Renaissance man]], he embodied "
          "{{scientific spirit, artistic talent and humanist sensibilities}}. [[Five hundred years have passed]] since Leonardo died {{in his "
          "home at Château du Clos Lucé, outside Tours, France}}. Yet [[far from fading into insignificance]], his thinking [[has carried "
          "down the centuries]] and [[still surprises today]]."),
    "2": ("[[The Renaissance marked the transition]] from the 15th century to modernity and [[took place after the spread of the plague]] "
          "{{in the 14th century, which caused a global crisis resulting in some 200 million deaths across Europe and Asia}}. [[Today, "
          "the world is on the cusp of a climate crisis]], which is predicted to cause {{widespread displacement, extinctions and death}}, "
          "if left unaddressed. Then, as now, [[radical solutions were called for]] to revolutionise the way people lived and [[safeguard "
          "humanity against catastrophe]]."),
}

# ============================================================ lecture 1: read actively, paragraphs 1-2, the linking words

TITLE_ROWS = [
    {"key": "t1", "head": "Tiêu đề", "en": "An ideal city", "vi": "Chủ đề: một thành phố lý tưởng."},
    {"key": "t2", "head": "Phụ đề", "en": "Leonardo da Vinci's ideal city was centuries ahead of its time", "vi": "Ý của cả bài: thành phố đi trước thời đại hàng thế kỷ."},
]
LINKS = [
    {"key": "l1", "head": "Yet far from …", "en": "Yet far from fading into insignificance, his thinking … still surprises today.", "vi": "Trái với điều ta tưởng: không hề bị quên."},
    {"key": "l2", "head": "Although …", "en": "Although the Renaissance is renowned as an era of … progress in art, it is rarely noted that …", "vi": "Nhượng bộ trước, ý chính nằm ở vế sau."},
    {"key": "l3", "head": "Indeed", "en": "Indeed, this idea … wasn't implemented until the 1920s and 1930s.", "vi": "Nhấn mạnh, đưa thêm bằng chứng cho câu trước."},
]
FACT_VIEW = [
    {"key": "v1", "head": "True, False, Not Given", "en": "information in the passage", "vi": "Hỏi thông tin: bài nói gì."},
    {"key": "v2", "head": "Yes, No, Not Given", "en": "the writer's views", "vi": "Hỏi ý kiến của người viết (tuần trước)."},
    {"key": "v3", "head": "Cách làm", "en": "chunk by chunk", "vi": "Giống nhau: chia cụm, đối chiếu từng cụm."},
]

READ_1 = [
    {"kind": "title", "hook": "Một thành phố chưa từng được xây. Vì sao người ta vẫn nói nó đi trước thời đại?", "lines": [
        {"say": "Một thành phố chưa từng được xây. Vì sao năm trăm năm sau, người ta vẫn nói nó đi trước thời đại?", "show": "hook"},
        {"say": "Hôm nay đọc một bài về thành phố lý tưởng của Leonardo. Trước hết, tóm tắt từng đoạn để có bản đồ của bài; câu hỏi để sau."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Trước khi đọc", "title": "Tiêu đề và phụ đề",
     "data": {"cols": ["Phần", "Trong bài", "Nói gì"], "rows": TITLE_ROWS, "rule": "Phụ đề nói trước ý của cả bài. Khi đọc, tìm xem từng đoạn chứng minh ý đó thế nào."}, "lines": [
        {"say": "Đọc tiêu đề trước: một thành phố lý tưởng.", "show": "t1"},
        {"say": "Phụ đề nói luôn ý của cả bài: thành phố lý tưởng của Leonardo đi trước thời đại hàng thế kỷ.", "show": "t2"},
        {"en": "Leonardo da Vinci's ideal city was centuries ahead of its time."},
        {"say": "Tuần trước, phụ đề là một câu hỏi. Lần này phụ đề là một nhận định. Khi đọc, tìm xem từng đoạn chứng minh nhận định đó thế nào.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "para_filter", "eyebrow": "Đoạn 1 · đoạn thứ nhất", "title": "Thiên tài Leonardo",
     "data": {"segs": segs(MARK["1"]), "chain": ["genius", "Renaissance man", "500 years", "still surprises"],
              "main": "Leonardo là một thiên tài toàn diện; sau năm trăm năm, tư duy của ông vẫn gây bất ngờ.",
              "value": "Mở đầu: giới thiệu Leonardo, vì sao ông còn đáng nói hôm nay."}, "lines": [
        {"say": "Đoạn thứ nhất. Tô vàng từ khóa: chữ thiên tài gắn với tên Leonardo, một con người Phục Hưng thực thụ, năm trăm năm đã trôi qua, tư duy của ông vẫn còn gây bất ngờ.", "show": "keep"},
        {"say": "Phần bị gạch là danh sách tài năng của ông, rồi tên nơi ông mất. Đó là chi tiết; bỏ đi, ý của đoạn không mất.", "show": "drop"},
        {"say": "Để ý con số năm trăm năm: bài gắn nó với một việc rất cụ thể. Gặp con số, ghi nhớ nó đi với việc gì.", "show": "sum"},
        {"en": "Yet far from fading into insignificance, his thinking has carried down the centuries and still surprises today.", "vi": "Thế nhưng, không hề chìm vào quên lãng, tư duy của ông đã đi qua nhiều thế kỷ và hôm nay vẫn còn gây bất ngờ.", "gap": True},
        {"say": "Ý chính: Leonardo là một thiên tài toàn diện; sau năm trăm năm, tư duy của ông vẫn gây bất ngờ.", "show": "main"},
        {"say": "Giá trị: đoạn này mở đầu, cho biết vì sao Leonardo còn đáng nói hôm nay.", "show": "value"},
    ]},
    {"kind": "scene", "visual": "para_filter", "eyebrow": "Đoạn 2 · đoạn thứ hai", "title": "Hai thời đại, hai cuộc khủng hoảng",
     "data": {"segs": segs(MARK["2"]), "chain": ["Renaissance after plague", "today: climate crisis", "radical solutions needed"],
              "main": "Thời Phục Hưng đến sau một khủng hoảng lớn; hôm nay thế giới cũng đứng trước một khủng hoảng, cũng cần giải pháp triệt để.",
              "value": "Nối thời của Leonardo với hôm nay: vì sao bài này đáng đọc."}, "lines": [
        {"say": "Đoạn thứ hai. Tô vàng: thời Phục Hưng là một bước chuyển tiếp, đến sau đại dịch hạch. Hôm nay thế giới đứng bên bờ một khủng hoảng khí hậu. Cần những giải pháp triệt để để bảo vệ nhân loại khỏi thảm họa.", "show": "keep"},
        {"say": "Phần bị gạch là con số người chết của dịch hạch, rồi những hậu quả cụ thể của khủng hoảng khí hậu. Đó là chi tiết.", "show": "drop"},
        {"say": "Đoạn này đặt hai thời đại cạnh nhau. Khi tóm tắt, chỉ ghi điều bài thật sự nói về hai thời đó; đừng tự thêm một phép so sánh mà bài không làm.", "show": "sum"},
        {"en": "Today, the world is on the cusp of a climate crisis.", "vi": "Hôm nay, thế giới đang đứng bên bờ một cuộc khủng hoảng khí hậu.", "gap": True},
        {"say": "Ý chính: thời Phục Hưng đến sau một khủng hoảng lớn; hôm nay thế giới cũng đứng trước một khủng hoảng, cũng cần giải pháp triệt để.", "show": "main"},
        {"say": "Giá trị: đoạn này nối thời của Leonardo với hôm nay, cho biết vì sao bài đáng đọc.", "show": "value"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Từ nối trong bài", "title": "Câu sau đồng ý, phản bác hay nhấn mạnh?",
     "data": {"cols": ["Từ nối", "Trong bài", "Báo hiệu"], "rows": LINKS, "rule": "Từ nối cho biết câu sau đi cùng hướng hay ngược hướng câu trước. Khi tóm tắt đoạn, giữ lại vế mang ý chính."}, "lines": [
        {"say": "Bài này dùng ba từ nối đáng để ý. Thứ nhất, ở cuối đoạn một: thế nhưng, không hề. Câu này đi ngược điều người đọc có thể nghĩ: năm trăm năm thì hẳn đã bị quên.", "show": "l1"},
        {"say": "Thứ hai, ở đầu đoạn bốn: mặc dù. Vế đầu là điều ai cũng biết, Phục Hưng nổi tiếng về nghệ thuật. Ý chính của người viết nằm ở vế sau.", "show": "l2"},
        {"say": "Thứ ba, ở đoạn bảy và đoạn mười: thật vậy. Câu sau nhấn mạnh, đưa thêm bằng chứng cho câu trước.", "show": "l3"},
        {"say": "Từ nối cho biết câu sau đi cùng hướng hay ngược hướng câu trước. Khi tóm tắt một đoạn, giữ lại vế mang ý chính.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Dạng câu hỏi hôm nay", "title": "Thông tin hay ý kiến?",
     "data": {"cols": ["Dạng", "Hỏi về", "Nghĩa"], "rows": FACT_VIEW, "rule": "Hai dạng hỏi khác nhau, cách làm giống nhau: False hay No đều phải có ý ngược trong bài."}, "lines": [
        {"say": "Bài này hỏi True, False, Not Given: hỏi thông tin trong bài, bài nói gì.", "show": "v1"},
        {"say": "Tuần trước là Yes, No, Not Given: hỏi ý kiến của người viết.", "show": "v2"},
        {"say": "Cách làm giống hệt nhau: chia câu thành cụm, đối chiếu từng cụm với bài.", "show": "v3"},
        {"say": "Hai dạng hỏi khác nhau, cách làm giống nhau. Muốn chọn False, cũng như chọn No, bài phải có một ý ngược.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: chuỗi từ khóa cho đoạn 3 đến 6, rồi hai buổi từ của bài.", "lines": [
        {"say": "Hết buổi đọc thứ nhất. Bạn tự viết chuỗi từ khóa cho đoạn thứ ba đến đoạn thứ sáu, rồi học từ của bài ở hai buổi tiếp theo.", "show": "title"},
    ]},
]

# ============================================================ the two vocabulary sittings

FROM_WEEK = [
    {"key": "d1", "head": "genius", "en": "The word 'genius' is universally associated with …", "vi": "thiên tài, từ của tuần một"},
    {"key": "d2", "head": "era", "en": "an era of incredible progress in art and architecture", "vi": "thời đại, từ của tuần ba"},
    {"key": "d3", "head": "navigate", "en": "to make it easier for boats to navigate inland", "vi": "đi lại, tìm đường, từ của ngày hai"},
    {"key": "d4", "head": "infrastructure", "en": "with efficient transport infrastructure", "vi": "cơ sở hạ tầng, từ của ngày bốn"},
]
FAMILY = [
    {"key": "f1", "head": "sustainable", "en": "unsustainable", "vi": "bền vững → không bền vững (cả hai có trong bài)"},
    {"key": "f2", "head": "renovate", "en": "renovation", "vi": "cải tạo → việc cải tạo"},
    {"key": "f3", "head": "implement", "en": "implementation", "vi": "thực hiện → sự thực hiện"},
    {"key": "f4", "head": "integrate", "en": "integration", "vi": "kết hợp → sự hòa nhập, kết hợp"},
]

SITTING_1 = [
    {"kind": "title", "hook": "Một đại dịch, một khủng hoảng khí hậu: hai thời đại giống nhau ở điểm nào?", "lines": [
        {"say": "Một đại dịch năm xưa, một khủng hoảng khí hậu hôm nay: hai thời đại giống nhau ở điểm nào?", "show": "hook"},
        {"say": "Tám từ của buổi này đi cùng bốn đoạn đầu của bài đọc. Ưu tiên động từ và danh từ; một từ chỉ cần nhận ra khi đọc."},
    ]},
    {"kind": "word", "headword": "embody", "lines": [
        {"say": "Là hiện thân của một điều gì. Bài đọc nói Leonardo là hiện thân của tinh thần khoa học, tài năng nghệ thuật. Từ này chỉ cần nhận ra."},
    ]},
    {"kind": "word", "headword": "transition", "lines": [
        {"say": "Bước chuyển tiếp từ cái này sang cái khác. Thời Phục Hưng đánh dấu bước chuyển từ thế kỷ mười lăm sang thời hiện đại."},
        {"en": "The transition from school to university can be difficult.", "vi": "Bước chuyển từ trường phổ thông lên đại học có thể khó khăn.", "gap": True},
    ]},
    {"kind": "word", "headword": "displacement", "lines": [
        {"say": "Việc người dân phải rời bỏ nơi ở, vì chiến tranh hay thiên tai. Một từ rất hợp cho bài viết về biến đổi khí hậu."},
    ]},
    {"kind": "word", "headword": "extinction", "lines": [
        {"say": "Sự tuyệt chủng. Tính từ cùng họ: đã tuyệt chủng. Cụm hay gặp: có nguy cơ tuyệt chủng."},
        {"en": "Many animals are in danger of extinction.", "vi": "Nhiều loài động vật có nguy cơ tuyệt chủng.", "gap": True},
    ]},
    {"kind": "word", "headword": "safeguard", "lines": [
        {"say": "Bảo vệ, che chắn khỏi một mối nguy. Trang trọng hơn từ bảo vệ thông thường. Bài đọc nói cần giải pháp để bảo vệ nhân loại khỏi thảm họa."},
    ]},
    {"kind": "word", "headword": "catastrophe", "lines": [
        {"say": "Thảm họa rất lớn. Nhấn âm thứ hai. Tính từ cùng họ: mang tính thảm họa."},
        {"en": "The oil spill was an environmental catastrophe.", "vi": "Vụ tràn dầu là một thảm họa môi trường.", "gap": True},
    ]},
    {"kind": "word", "headword": "excessive", "lines": [
        {"say": "Quá mức, quá nhiều. Dự án thành phố lý tưởng của Leonardo không bao giờ thành hiện thực, vì chi phí quá cao."},
    ]},
    {"kind": "word", "headword": "renowned", "lines": [
        {"say": "Nổi tiếng, lừng danh, trang trọng hơn từ nổi tiếng thông thường. Đi với giới từ for: nổi tiếng về một điều gì."},
        {"en": "The city is renowned for its old bridges.", "vi": "Thành phố nổi tiếng với những cây cầu cổ.", "gap": True},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Gặp lại từ đã học", "title": "Từ cũ trong bài đọc",
     "data": {"cols": ["Từ", "Trong bài", "Nghĩa"], "rows": FROM_WEEK, "rule": "Từ gặp lại trong một bài đọc thật là bước đưa chúng vào trí nhớ dài hạn."}, "lines": [
        {"say": "Bài đọc này có nhiều từ bạn đã học. Chữ thiên tài: từ của tuần một.", "show": "d1"},
        {"say": "Một thời đại của những tiến bộ phi thường: từ thời đại của tuần ba.", "show": "d2"},
        {"say": "Thuyền đi vào sâu trong đất liền dễ hơn: từ của ngày hai, tuần này.", "show": "d3"},
        {"say": "Cơ sở hạ tầng giao thông hiệu quả: từ của ngày bốn. Để ý: đoạn mười lại viết nó ở số nhiều. Từ này thường không đếm được, nhưng khi nói từng hệ thống riêng thì có thể thêm đuôi số nhiều.", "show": "d4"},
        {"say": "Gặp lại từ trong một bài đọc thật, lần thứ hai, lần thứ ba: đó là cách đưa chúng vào trí nhớ dài hạn.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: tám từ của nửa sau bài đọc.", "lines": [
        {"say": "Hết buổi từ thứ nhất. Buổi sau là tám từ của nửa sau bài đọc: thực hiện, kết hợp, cải tạo, bền vững.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "Một ý tưởng phải chờ bốn trăm năm mới được thực hiện. Vì sao lâu đến vậy?", "lines": [
        {"say": "Một ý tưởng phải chờ bốn trăm năm mới được thực hiện. Vì sao lâu đến vậy?", "show": "hook"},
        {"say": "Tám từ của buổi này đi cùng nửa sau bài đọc."},
    ]},
    {"kind": "word", "headword": "discipline", "lines": [
        {"say": "Từ này có hai nghĩa: kỷ luật; một ngành học. Trong bài là nghĩa thứ hai: quy hoạch đô thị ra đời như một ngành học thực thụ."},
        {"en": "Economics is a relatively young discipline.", "vi": "Kinh tế học là một ngành học còn khá trẻ.", "gap": True},
    ]},
    {"kind": "word", "headword": "assemble", "lines": [
        {"say": "Tập hợp, gom lại; cũng là lắp ráp. Bài đọc nhắc tới bộ sưu tập giấy tờ của Leonardo lớn nhất từng được tập hợp."},
    ]},
    {"kind": "word", "headword": "implement", "lines": [
        {"say": "Đưa một kế hoạch, một ý tưởng vào thực hiện. Từ rất hay dùng trong bài viết về chính sách."},
        {"en": "The city plans to implement the new transport policy next year.", "vi": "Thành phố dự định thực hiện chính sách giao thông mới vào năm sau.", "gap": True},
    ]},
    {"kind": "word", "headword": "integrate", "lines": [
        {"say": "Kết hợp, hòa vào thành một khối. Thành phố tương lai được hình dung là gắn liền với thiên nhiên, nhất là với nước."},
    ]},
    {"kind": "word", "headword": "subdivision", "lines": [
        {"say": "Sự chia nhỏ ra các phần. Tiền tố sub nghĩa là nhỏ hơn, bên dưới. Trong bài: chia thành phố theo chức năng. Từ này chỉ cần nhận ra."},
    ]},
    {"kind": "word", "headword": "renovation", "lines": [
        {"say": "Việc cải tạo, tu sửa một công trình cũ. Thế kỷ mười chín, Paris được cải tạo theo những ý tưởng rất giống của Leonardo."},
        {"en": "The renovation of the old station cost millions.", "vi": "Việc cải tạo nhà ga cũ tốn hàng triệu.", "gap": True},
    ]},
    {"kind": "word", "headword": "contemporary", "lines": [
        {"say": "Hai nghĩa: thuộc về ngày nay, như nghệ thuật đương đại; và cùng thời với ai đó. Trong bài: nhiều thành phố ngày nay của Ý vẫn theo quy tắc của Leonardo."},
    ]},
    {"kind": "word", "headword": "sustainable", "lines": [
        {"say": "Bền vững. Đây là từ chủ chốt của mọi bài viết về đô thị và môi trường."},
        {"en": "We need a more sustainable way of living.", "vi": "Chúng ta cần một lối sống bền vững hơn.", "gap": True},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Một họ từ", "title": "Biết một từ, đoán được từ cùng họ",
     "data": {"cols": ["Gốc", "Cùng họ", "Nghĩa"], "rows": FAMILY, "rule": "Học từ thì học cả từ loại: biết một dạng, bạn nhận ra các dạng khác khi đọc."}, "lines": [
        {"say": "Bốn từ của hôm nay có họ hàng gần. Bền vững, thêm tiền tố un, thành không bền vững. Bài đọc dùng cả hai.", "show": "f1"},
        {"say": "Động từ cải tạo, thành danh từ việc cải tạo.", "show": "f2"},
        {"say": "Thực hiện, thành sự thực hiện.", "show": "f3"},
        {"say": "Kết hợp, thành sự hòa nhập, kết hợp.", "show": "f4"},
        {"say": "Học từ thì học cả từ loại. Biết một dạng, bạn nhận ra các dạng khác khi đọc.", "show": "rule"},
    ]},
    {"kind": "recap", "lines": [
        {"say": "Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: True, False, Not Given, điền một từ, mạo từ trong bài.", "lines": [
        {"say": "Hết buổi từ thứ hai. Buổi sau học cách kiểm câu True, False, Not Given theo từng cụm. Buổi đó cũng dạy cách điền tóm tắt chỉ một từ, rồi đọc lại mạo từ trong năm câu của bài.", "show": "title"},
    ]},
]

# ============================================================ lecture 2: the question types, the articles, the checking

TF_RULE = [
    {"key": "y1", "head": "TRUE", "en": "every chunk matches", "vi": "Mọi cụm đều có trong bài, nói cùng ý."},
    {"key": "y2", "head": "FALSE", "en": "one chunk says the opposite", "vi": "Có ít nhất một cụm bài nói ngược lại."},
    {"key": "y3", "head": "NOT GIVEN", "en": "one chunk is missing", "vi": "Có một cụm, hoặc mối liên hệ giữa các cụm, bài không nói tới."},
]
DEMO = [
    {"key": "s1", "head": "FALSE", "en": "The Ticino River runs | from Italy into Switzerland.", "vi": "Đoạn 5: from Switzerland into Italy, hướng ngược lại."},
    {"key": "s2", "head": "NOT GIVEN · con số", "en": "The Ticino River is 248 kilometres long | and the longest river in Italy.", "vi": "Con số đúng, nhưng bài không nói sông dài nhất."},
    {"key": "s3", "head": "NOT GIVEN · so sánh", "en": "Leonardo's canals | cost less than his walls.", "vi": "Bài có kênh và tường, không so chi phí."},
    {"key": "s4", "head": "NOT GIVEN · tên riêng", "en": "Haussmann | studied Leonardo's drawings.", "vi": "Bài có Haussmann và Paris, không nói ông xem bản vẽ."},
]
GAPS = [
    {"key": "g1", "head": "better ( ) for trade", "en": "noun", "vi": "Sau tính từ, trước giới từ: danh từ."},
    {"key": "g2", "head": "( ) times", "en": "adjective", "vi": "Đứng trước danh từ: tính từ."},
    {"key": "g3", "head": "such as ( )", "en": "noun, often plural", "vi": "Ví dụ cho một nhóm: thường là danh từ số nhiều."},
    {"key": "g4", "head": "Chỉ một từ", "en": "one word, spelt right", "vi": "Chép đúng một từ của bài, giữ đuôi số nhiều."},
]
ART_THE = [
    {"key": "a1", "head": "Thập kỷ", "en": "wasn't implemented until the 1920s and 1930s", "vi": "Thập kỷ: luôn có the."},
    {"key": "a2", "head": "Thế kỷ", "en": "the transition from the 15th century to modernity", "vi": "Thế kỷ, số thứ tự: luôn có the."},
    {"key": "a3", "head": "Thời kỳ", "en": "The Renaissance marked the transition …", "vi": "Tên một thời kỳ lịch sử: the."},
    {"key": "a4", "head": "Sông", "en": "a new city along the Ticino River", "vi": "Tên sông: luôn có the."},
]
ART_ZERO = [
    {"key": "z1", "head": "Châu lục", "en": "some 200 million deaths across Europe and Asia", "vi": "Tên châu lục, nước, thành phố: không mạo từ."},
    {"key": "z2", "head": "Danh từ trừu tượng", "en": "the birth of urbanism", "vi": "Nói chung, không đếm được: không mạo từ."},
    {"key": "z3", "head": "Nhắc lần đầu", "en": "as a true academic discipline", "vi": "Đếm được, số ít, một trong nhiều ngành: mạo từ không xác định."},
]
COUNT = [
    {"key": "k1", "head": "Sai True, False, Not Given", "en": "chunks", "vi": "Bỏ sót một cụm, hoặc chọn False khi bài không có ý ngược."},
    {"key": "k2", "head": "Sai câu điền một từ", "en": "word type · spelling", "vi": "Chưa đoán loại từ, chép hai từ, hoặc sai chính tả."},
    {"key": "k3", "head": "Sai mạo từ", "en": "four questions", "vi": "Hỏi lại: đếm được không, số ít không, đã biết chưa, thuộc nhóm nào."},
]

READ_2 = [
    {"kind": "title", "hook": "Câu nhận định có đúng con số trong bài. Đáp án là True chăng?", "lines": [
        {"say": "Câu nhận định có đúng một con số trong bài. Vậy đáp án là True? Chưa chắc. Đây là cái bẫy hay gặp nhất của dạng bài này.", "show": "hook"},
        {"say": "Buổi này học cách kiểm câu True, False, Not Given theo từng cụm, cách điền tóm tắt chỉ một từ. Rồi đọc lại năm câu của bài để giải thích từng mạo từ."},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "True, False, Not Given", "title": "Chia câu thành cụm, đối chiếu từng cụm",
     "data": {"cols": ["Đáp án", "Khi nào", "Nghĩa"], "rows": TF_RULE, "rule": "FALSE phải có ý ngược trong bài. NOT GIVEN là có một cụm bài không nói tới. Không có ý ngược thì không chọn FALSE."}, "lines": [
        {"say": "Đầu tiên, chia câu nhận định thành ba, bốn cụm nhỏ, rồi đối chiếu từng cụm với bài. Mọi cụm đều khớp: True.", "show": "y1"},
        {"say": "Có một cụm bị bài nói ngược lại: False.", "show": "y2"},
        {"say": "Có một cụm bài không nhắc tới, hoặc bài có đủ các cụm nhưng không nói chúng liên quan với nhau: Not Given.", "show": "y3"},
        {"say": "Muốn chọn False, bài bắt buộc phải có một ý ngược. Not Given là thiếu một cụm. Tìm mãi không thấy ý ngược, đừng chọn False.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Thử bốn câu", "title": "Ba bẫy Not Given của bài này",
     "data": {"cols": ["Đáp án", "Câu nhận định", "Trong bài"], "rows": DEMO, "rule": "Câu giữ một con số, một tên riêng của bài, hoặc thêm một phép so sánh: kiểm xem bài có nói đúng mối liên hệ đó không. Không có, mà cũng không có ý ngược: NOT GIVEN."}, "lines": [
        {"say": "Thử bốn câu tự đặt, không phải câu của đề. Câu một: con sông chảy từ Ý sang Thụy Sĩ. Đoạn năm nói chảy từ Thụy Sĩ vào Ý. Hướng bị đảo ngược: đó là một ý ngược, nên False.", "show": "s1"},
        {"say": "Câu hai giữ đúng con số của bài: con sông dài hai trăm bốn mươi tám ki lô mét. Rồi ghép thêm: và là con sông dài nhất nước Ý. Bài không nói vậy, cũng không nói ngược lại: Not Given.", "show": "s2"},
        {"say": "Câu ba thêm một phép so sánh: kênh đào của Leonardo rẻ hơn tường thành. Bài có kênh, có tường, nhưng không so chi phí: Not Given.", "show": "s3"},
        {"say": "Câu bốn giữ hai tên riêng của bài: Haussmann và Paris. Rồi kể thêm một việc: Haussmann đã nghiên cứu bản vẽ của Leonardo. Bài không kể việc đó: Not Given.", "show": "s4"},
        {"say": "Con số đúng, tên riêng đúng, chưa có nghĩa là câu đúng. Kiểm xem bài có nói đúng mối liên hệ đó không. Không có, mà cũng không có ý ngược, thì là Not Given.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Điền tóm tắt, một từ", "title": "Nhìn chữ quanh chỗ trống trước",
     "data": {"cols": ["Quanh chỗ trống", "Cần gì", "Nghĩa"], "rows": GAPS, "rule": "Đoán loại từ trước, rồi mới tìm trong bài. Đề chỉ cho một từ: chép đúng từ đó, đúng chính tả, giữ đuôi số nhiều."}, "lines": [
        {"say": "Bài tóm tắt có bảy chỗ trống, mỗi chỗ chỉ một từ lấy từ bài đọc. Chỗ trống đứng sau một tính từ, trước giới từ for: cần một danh từ.", "show": "g1"},
        {"say": "Chỗ trống đứng ngay trước danh từ thời đại: cần một tính từ.", "show": "g2"},
        {"say": "Sau cụm ví dụ như: thường là danh từ số nhiều, vì nó nêu ví dụ cho một nhóm.", "show": "g3"},
        {"say": "Đề chỉ cho một từ. Thấy trong bài một cụm hai từ, chỉ chép từ chính. Từ ở số nhiều thì giữ đuôi số nhiều; sai chính tả là mất điểm.", "show": "g4"},
        {"say": "Đoán loại từ trước, rồi mới tìm trong bài. Chép đúng một từ, đúng chính tả.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Mạo từ trong bài", "title": "Những nhóm luôn đi với the",
     "data": {"cols": ["Nhóm", "Câu trong bài", "Vì sao"], "rows": ART_THE, "rule": "Thập kỷ, thế kỷ, tên thời kỳ lịch sử, tên sông: luôn có the."}, "lines": [
        {"say": "Giờ đọc lại năm câu của bài, giải thích từng mạo từ. Câu thứ nhất, ở đoạn bảy: ý tưởng ấy mãi tới những năm hai mươi, ba mươi mới được thực hiện. Thập kỷ luôn có the.", "show": "a1"},
        {"en": "This idea wasn't implemented until the 1920s and 1930s.", "vi": "Ý tưởng này mãi tới những năm 1920 và 1930 mới được thực hiện.", "gap": True},
        {"say": "Câu thứ hai, ở đoạn hai, có hai mạo từ. Thế kỷ viết bằng số thứ tự: luôn có the.", "show": "a2"},
        {"say": "Cũng câu đó, thời Phục Hưng là tên một thời kỳ lịch sử: cũng có the.", "show": "a3"},
        {"en": "The Renaissance marked the transition from the 15th century to modernity.", "vi": "Thời Phục Hưng đánh dấu bước chuyển từ thế kỷ mười lăm sang thời hiện đại.", "gap": True},
        {"say": "Câu thứ ba, ở đoạn năm: một thành phố mới dọc theo con sông. Tên sông luôn có the.", "show": "a4"},
        {"say": "Thập kỷ, thế kỷ, tên một thời kỳ lịch sử, tên sông: luôn có the.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Mạo từ trong bài", "title": "Khi nào không có mạo từ?",
     "data": {"cols": ["Nhóm", "Câu trong bài", "Vì sao"], "rows": ART_ZERO, "rule": "Tên châu lục, nước, thành phố, danh từ trừu tượng nói chung: không mạo từ. Danh từ đếm được số ít nhắc lần đầu: mạo từ không xác định."}, "lines": [
        {"say": "Câu thứ tư, ở đoạn hai: số người chết trên khắp châu Âu và châu Á. Tên châu lục không có mạo từ. Tên nước, tên thành phố cũng vậy.", "show": "z1"},
        {"en": "Some 200 million deaths across Europe and Asia.", "vi": "Khoảng hai trăm triệu người chết trên khắp châu Âu và châu Á.", "gap": True},
        {"say": "Câu thứ năm, ở đoạn bốn, có hai chỗ đáng để ý. Quy hoạch đô thị là một danh từ trừu tượng, dùng theo nghĩa chung: không mạo từ.", "show": "z2"},
        {"say": "Còn ngành học là danh từ đếm được, số ít, nhắc lần đầu, một trong nhiều ngành: mạo từ không xác định.", "show": "z3"},
        {"en": "The 15th century also marked the birth of urbanism as a true academic discipline.", "vi": "Thế kỷ mười lăm cũng đánh dấu sự ra đời của quy hoạch đô thị như một ngành học thực thụ.", "gap": True},
        {"say": "Tên châu lục, nước, thành phố, danh từ trừu tượng nói chung: không mạo từ. Danh từ đếm được số ít, nhắc lần đầu: mạo từ không xác định.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Sau khi làm", "title": "Đếm câu sai, tìm bước hỏng",
     "data": {"cols": ["Sai ở đâu", "Bước", "Làm lại gì"], "rows": COUNT, "rule": "Đếm câu sai, rồi tìm đúng bước đã làm hỏng. Chữa đúng chỗ khó, không chữa tràn lan."}, "lines": [
        {"say": "Làm xong, đếm số câu sai trước khi đọc lời giải. Sai câu True, False, Not Given: thường là bỏ sót một cụm, hoặc chọn False khi bài không có ý ngược.", "show": "k1"},
        {"say": "Sai câu điền một từ: thường là chưa đoán loại từ, chép hai từ, hoặc sai chính tả.", "show": "k2"},
        {"say": "Sai câu mạo từ: hỏi lại bốn câu. Đếm được không, số ít không, người đọc đã biết là cái nào chưa, có thuộc nhóm luôn đi với the không.", "show": "k3"},
        {"say": "Đếm câu sai, rồi tìm đúng bước đã làm hỏng. Chữa đúng chỗ khó, không chữa tràn lan.", "show": "rule"},
    ]},
    {"kind": "end", "next": "Tiếp theo: chuỗi từ khóa cho đoạn 7 đến 11, rồi mới làm câu hỏi.", "lines": [
        {"say": "Hết phần giảng. Bạn tự viết chuỗi cho đoạn thứ bảy đến đoạn cuối, rồi một câu nói vì sao thành phố này đi trước thời đại. Sau đó mới làm câu hỏi, rồi đếm câu sai và chữa đúng chỗ khó.", "show": "title"},
    ]},
]

S_WORDS = [
    ["embody", "transition", "displacement", "extinction", "safeguard", "catastrophe", "excessive", "renowned"],
    ["discipline", "assemble", "implement", "integrate", "subdivision", "renovation", "contemporary", "sustainable"],
]
TITLES = ["Từ của bài · đoạn 1 đến 4", "Từ của bài · đoạn 4 đến 11"]
LECTURES = [SITTING_1, SITTING_2]
READ_TITLES = ["Đọc chủ động · bản đồ của bài, đoạn 1 và 2", "Đọc chủ động · True, False, Not Given, một từ và mạo từ"]
SUMMARY_TITLE = "Đọc chậm · Câu 34–40 · điền tóm tắt, một từ"
ARTICLE_TITLE = "Ngữ pháp trong bài · mạo từ của bài đọc"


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


CHAIN_FRAME = ["Đọc lại đoạn trong bài đọc (mở ở phần câu hỏi, chưa cần làm câu hỏi).",
               "Tô từ khóa của từng câu, bỏ ví dụ, tên riêng và con số.",
               "Nối những chữ còn lại bằng mũi tên, rồi nói ý chính của đoạn trong một câu."]
CHAIN_CHECK = ["Mỗi đoạn có một chuỗi, mỗi mắt xích chỉ hai đến bốn chữ.", "Không còn ví dụ, tên riêng, con số trong chuỗi.",
               "Chuỗi đọc lên vẫn kể được ý của đoạn."]


def finish(sessions: list[dict], bank: dict[str, list[dict]]) -> list[dict]:
    """The order of the day: read actively (title, paragraphs 1-2, then the learner's 3-6), the words, the question
    types and the articles (then the learner's 7-11), and the questions last: 27-33, the summary 34-40, the articles."""
    mine = next(s for s in sessions if s["title_vi"].startswith("Vận dụng"))
    m1, m2 = mine["check"]
    for w in bank["writing"]:
        if w["id"] in (m1, m2):
            w["framework_vi"] = CHAIN_FRAME
            w["checklist_vi"] = CHAIN_CHECK
            w["instruction_vi"] = w["instruction_vi"].split(" Gõ bằng")[0] + " Gõ bằng bàn phím tiếng Anh. Viết theo ý hiểu của bạn; bài mẫu chỉ để so sau khi viết."
            w["title_vi"] = "Chuỗi từ khóa · Tuần 4 · Ngày 6"
            w["limits"] = {"min": 10, "max": 90}
            w["model_note_vi"] = "Chuỗi mẫu chỉ là một cách tóm; chuỗi của bạn khác chữ vẫn đúng nếu giữ được ý chính."
    for k in ("build", "reading"):  # the book's name stays off the item titles: name them by question
        for e in bank[k]:
            if e["id"].startswith("G1D46KW6S-"):
                i = int(e["id"].rsplit("-", 1)[1])
                e["title_vi"] = f"Tóm tắt · câu {33 + i}"
            elif e["id"].startswith("G1D46KW6M-"):
                i = int(e["id"].rsplit("-", 1)[1])
                e["title_vi"] = f"Mạo từ trong bài ({i}/11)"
    read1 = {"title_vi": READ_TITLES[0], "lecture": READ_1, "check": [m1],
             "can_do_vi": "Sau buổi này bạn tóm tắt được mỗi đoạn thành chuỗi từ khóa, nhận ra từ nối báo hiệu ý chính, phân biệt câu hỏi thông tin với câu hỏi ý kiến.",
             "use_vi": "Hiểu từng đoạn trước rồi mới làm câu hỏi: câu hỏi đi theo thứ tự của bài, bản đồ giúp tìm đúng chỗ."}
    read2 = {"title_vi": READ_TITLES[1], "lecture": READ_2, "check": [m2],
             "can_do_vi": "Sau buổi này bạn kiểm được câu True, False, Not Given theo từng cụm, đoán loại từ trước khi điền một từ, giải thích được mạo từ trong câu của bài.",
             "use_vi": "Hai dạng câu hỏi này hay đánh lừa người đọc bằng chính chữ, con số và tên riêng của bài; đối chiếu từng cụm mới tránh được bẫy."}
    vocab = [s for s in sessions if s.get("lecture") in LECTURES]
    rest = [s for s in sessions if s is not mine and s not in vocab]
    tf = next(s for s in rest if s["title_vi"].startswith("Đọc chậm"))
    tf["can_do_vi"] = "Sau buổi này bạn trả lời được câu True, False, Not Given bằng việc hiểu bài và giải thích được vì sao mỗi đáp án đúng."
    summ = next(s for s in rest if s["check"] and s["check"][0].startswith("G1D46KW6S-"))
    summ.update({"title_vi": SUMMARY_TITLE,
                 "can_do_vi": "Sau buổi này bạn điền được tóm tắt chỉ một từ: đoán loại từ, tìm đúng đoạn, chép đúng một từ của bài.",
                 "use_vi": "Mở lại bài đọc ở buổi câu 27–33 để tìm từ. Chép sai chính tả hay thừa một từ đều bị tính là sai."})
    arts = next(s for s in rest if s["check"] and s["check"][0].startswith("G1D46KW6M-"))
    arts.update({"title_vi": ARTICLE_TITLE,
                 "can_do_vi": "Sau buổi này bạn chọn và giải thích được mạo từ trong mười một câu của bài đọc.",
                 "use_vi": "Mạo từ là lỗi hay gặp nhất trong bài viết; đọc lại câu thật của một bài đọc là cách học chắc nhất."})
    others = [s for s in rest if s not in (tf, summ, arts)]
    sessions[:] = [read1, *vocab, read2, tf, summ, arts, *others]
    for s in sessions:
        assert len(s["title_vi"]) <= 70, s["title_vi"]
    return sessions
