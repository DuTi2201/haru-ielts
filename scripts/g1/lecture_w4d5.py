"""Week 4 · Day 5 (build day 45): movement and transport, the vocabulary day. Three lectures written by hand
(lesson_audio.build_authored_lecture), one per word group; vocab_day() gives each of the first three sittings its
lecture and title. Same format as lecture_w3d5.py.

Sources: session 9 of the course, stages 3-5 (docs/WEEK4_PLAN.md, day 5): choose a verb of movement by who moves,
not by where (a thief creeps, a confident speaker strides; a guest is asked to step this way), slip for a person on
a slippery floor against skid for wheels and trip over for an obstacle, grab, grasp and clutch, wander, roam and
drift, the filter (learn ascend, descend, accelerate to use; clamber, creep, stride only to recognise), velocity
remembered by the v of physics, the prepositions of commute, migrate and emigrate, the pairs of exercise D
(pedestrian / passer-by, steer / pilot, hiker / hitchhiker, cargo / load, quay / pier) and the pronunciations the
class corrected (clutched and the irregular pasts, route, quay); single / return against the American round trip.
Corrections made before use: the class note gives load as goods "being carried" and cargo as goods in general; the
dictionaries give cargo as goods carried by ship or plane and load as what a vehicle (above all a lorry) carries, and
that is what is taught. The note that the past perfect is "almost always" used with before is not repeated: with
before the order is already clear and the past simple is also correct.
Examples are the lecture's own: no exercise sentence of the book is read out, and no exercise answer is given.
Not taught: phrasal verbs (exercise E onwards), exercise B paragraph 5 (immigration), the participle clause of A3.

Pronunciations: Oxford Learner's Dictionaries, British English, read 2026-12-11.
"""

PRON = {
    "grab": "/ɡræb/",
    "creep": "/kriːp/",
    "stride": "/straɪd/",
    "slip": "/slɪp/",
    "wander": "/ˈwɒndə(r)/",
    "approach": "/əˈprəʊtʃ/",
    "accelerate": "/əkˈseləreɪt/",
    "ascend": "/əˈsend/",
    "descend": "/dɪˈsend/",
    "commute": "/kəˈmjuːt/",
    "destination": "/ˌdestɪˈneɪʃn/",
    "route": "/ruːt/",
    "migrate": "/maɪˈɡreɪt/",
    "legroom": "/ˈleɡruːm/",
    "pedestrian": "/pəˈdestriən/",
    "cargo": "/ˈkɑːɡəʊ/",
}

NOTES = {
    "grab": "Chộp lấy nhanh, vội: grab a sandwich, grab your coat. Quá khứ: grabbed.",
    "creep": "Đi rón rén, lén lút, như kẻ trộm. Quá khứ bất quy tắc: crept /krept/. Chỉ cần nhận ra.",
    "stride": "Sải bước dài, tự tin. Quá khứ bất quy tắc: strode /strəʊd/. Chỉ cần nhận ra.",
    "slip": "Người trượt chân trên mặt trơn. Xe trượt bánh thường là skid; vấp vào vật cản là trip over.",
    "wander": "Đi thơ thẩn, không có đích rõ: wander around the old town. roam là đi khắp một vùng rộng.",
    "approach": "Động từ không cần to: approach the bridge. Danh từ (cách tiếp cận) thì có to: a new approach to teaching.",
    "accelerate": "Tăng tốc (= speed up). Khi viết còn dùng cho xu hướng: growth accelerated.",
    "ascend": "Đi lên, bay lên; trang trọng hơn go up. Không thêm up sau ascend.",
    "descend": "Đi xuống, hạ xuống; trang trọng hơn go down. Đọc /dɪˈsend/.",
    "commute": "Đi làm và về mỗi ngày: commute to and from work. Người đi làm như vậy: commuter.",
    "destination": "Nơi đến cuối cùng: a popular tourist destination.",
    "route": "Con đường đi từ nơi này đến nơi kia: the quickest route, a bus route. Anh–Anh đọc /ruːt/.",
    "migrate": "Chuyển đến nơi khác sống: migrate to cities. Rời nước mình: emigrate from.",
    "legroom": "Chỗ để chân giữa hai hàng ghế; không đếm được: not much legroom, less legroom.",
    "pedestrian": "Người đi bộ, đối lập với xe cộ: a pedestrian zone. Người tình cờ đi ngang qua: passer-by.",
    "cargo": "Hàng chở trên tàu thủy, máy bay. Hàng trên xe tải thường gọi là load.",
}


def _row(key, icon, head, en, vi):
    r = {"key": key, "head": head, "en": en, "vi": vi}
    if icon:
        r["icon"] = icon
    return r


WHO = [
    _row("w1", "eye", "creep · rón rén", "The thief crept into the room.", "Lén lút, cố không gây tiếng động."),
    _row("w2", "speaker", "stride · sải bước", "The new boss strode into the room.", "Bước dài, tự tin."),
    _row("w3", "house", "step · lời mời lịch sự", "Please step this way.", "Mời khách đi lối này: cụm cố định."),
]
FALL = [
    _row("s1", None, "slip · trượt chân", "Be careful not to slip on the wet floor.", "Người, trên mặt trơn."),
    _row("s2", None, "trip over · vấp", "He tripped over a cable.", "Chân vướng vào vật cản."),
    _row("s3", None, "skid · trượt bánh", "The bus skidded on the icy road.", "Thường nói về xe."),
    _row("s4", None, "slide · lướt, trượt êm", "The children slid across the ice.", "Lướt đều trên mặt phẳng."),
]
HANDS = [
    _row("h1", "bolt", "grab · chộp vội", "He grabbed a sandwich on his way to the station.", "Nhanh, vội."),
    _row("h2", "grasp", "grasp · nắm chắc", "She grasped the rope with both hands.", "Chắc tay; còn có nghĩa là hiểu."),
    _row("h3", "heart", "clutch · giữ chặt", "The boy clutched his teddy bear.", "Thường vì sợ hay vì đau."),
]
ROAM = [
    _row("r1", None, "wander · đi thơ thẩn", "We wandered around the old town for hours.", "Không vội, không có đích rõ."),
    _row("r2", None, "roam · đi khắp vùng rộng", "Elephants roam freely in the national park.", "Người hay thú; nhấn vào vùng rộng."),
    _row("r3", None, "drift · trôi dạt", "The boat drifted out to sea.", "Không tự điều khiển được."),
]
ENDS = [
    _row("n1", None, "clutched · /klʌtʃt/", "She clutched her bag.", "Sau /tʃ/, đuôi -ed đọc là /t/."),
    _row("n2", None, "crept · /krept/", "The cat crept towards the bird.", "creep thành crept."),
    _row("n3", None, "strode · /strəʊd/", "She strode across the hall.", "stride thành strode."),
]
FLIGHT = [
    _row("f1", "plane", "ascend · lên", "The plane slowly ascended through the clouds.", "Trang trọng hơn go up."),
    _row("f2", "trend", "descend · xuống", "The plane began to descend towards the airport.", "Trang trọng hơn go down."),
    _row("f3", "roadmap", "approach · đến gần", "The train is now approaching the station.", "Động từ: không cần to."),
]
SPEED = [
    _row("a1", "car", "accelerate · tăng tốc", "The car accelerated onto the motorway.", "Gặp lại từ của tuần 2."),
    _row("a2", "trend", "accelerate · tả xu hướng", "Urban growth accelerated after 2010.", "Dùng được trong Task 1."),
    _row("a3", "rocket", "velocity · vận tốc", "The rocket reached a velocity of 11 kilometres per second.", "Nhớ bằng chữ v của môn Vật lý."),
]
EXTRA = [
    {"key": "x1", "wrong": "The train is approaching to the station.", "right": "The train is approaching the station.", "why": "Động từ approach không cần to."},
    {"key": "x2", "wrong": "We ascended up the mountain.", "right": "We ascended the mountain.", "why": "ascend đã có nghĩa là lên: bỏ up."},
    {"key": "x3", "wrong": "The plane descended down slowly.", "right": "The plane descended slowly.", "why": "descend đã có nghĩa là xuống: bỏ down."},
]
DAILY = [
    _row("m1", "car", "commute · đi làm mỗi ngày", "Many people commute to and from work by train.", "Đi rồi về, lặp lại mỗi ngày."),
    _row("m2", "roadmap", "route · tuyến đường", "This is the quickest route to the airport.", "Con đường từ nơi này đến nơi kia."),
    _row("m3", "suitcase", "destination · điểm đến", "Da Nang is a popular tourist destination.", "Nơi đến cuối cùng."),
    _row("m4", "calendar", "a return · a single", "A return to Oxford, please.", "Vé khứ hồi, vé một chiều (Anh–Anh)."),
]
MOVE = [
    _row("g1", None, "migrate to · chuyển đến", "Many young people migrate to cities to find work.", "Người, chim, thú đều dùng được."),
    _row("g2", None, "emigrate from · rời nước mình", "His grandparents emigrated from Italy.", "Nhìn từ nước ra đi."),
    _row("g3", None, "immigrate to · nhập cư", "They immigrated to Canada in 2005.", "Nhìn từ nước đến."),
]
ROAD = [
    _row("o1", None, "pedestrian · người đi bộ", "The city has built a new bridge for pedestrians and cyclists.", "Đối lập với xe cộ."),
    _row("o2", None, "passer-by · người qua đường", "A passer-by called an ambulance.", "Tình cờ đi ngang qua."),
    _row("o3", None, "hiker · người đi bộ đường dài", "Hikers love these mountain paths.", "Đi bộ để vui, để khỏe."),
    _row("o4", None, "hitchhiker · người xin đi nhờ xe", "We stopped to pick up a hitchhiker.", "Giơ ngón cái bên đường."),
]
CARRY = [
    _row("t1", "plane", "legroom · chỗ để chân", "There isn't much legroom in economy class.", "Không đếm được: much, less."),
    _row("t2", "anchor", "cargo · hàng trên tàu, máy bay", "The ship was carrying a cargo of rice.", "Gần nghĩa freight của ngày 4."),
    _row("t3", "car", "load · hàng trên xe", "The van was carrying a load of bricks.", "Thứ một chiếc xe đang chở."),
    _row("t4", "wrench", "steer · pilot", "You steer a boat, but you pilot a plane.", "Cầm lái xe, tàu: steer; lái máy bay: pilot."),
]
SAY = [
    _row("p1", None, "route · /ruːt/", "Which route do you take to work?", "Anh–Anh đọc như root."),
    _row("p2", None, "quay · /kiː/", "The boats are tied up at the quay.", "Bến dọc bờ; đọc như key."),
    _row("p3", None, "pedestrian · /pəˈdestriən/", "Watch out for pedestrians.", "Nhấn âm tiết thứ hai."),
]

SITTING_1 = [
    {"kind": "title", "hook": "Một kẻ trộm và một sếp mới cùng đi vào một căn phòng. Có dùng chung một động từ không?", "lines": [
        {"say": "Một kẻ trộm và một vị sếp mới cùng đi vào một căn phòng. Cùng là đi vào phòng, tiếng Anh có dùng chung một động từ không?", "show": "hook"},
        {"say": "Buổi này học cách chọn động từ chuyển động theo người đi, rồi năm từ: chộp lấy, rón rén, sải bước, trượt chân, đi thơ thẩn."},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Nhìn người đi, không nhìn nơi đi", "title": "creep, stride, step",
     "data": {"rows": WHO, "rule": "Chọn động từ chuyển động theo chủ thể và dáng đi, không theo nơi chốn: kẻ lén lút thì creep, người tự tin thì stride. Mời khách đi lối này: step this way."}, "lines": [
        {"say": "Căn phòng chỉ cho biết nơi đi. Muốn chọn động từ, hãy nhìn người đi. Kẻ trộm đi rón rén, cố không gây một tiếng động nào.", "show": "w1"},
        {"en": "The thief crept into the room.", "vi": "Tên trộm rón rén lẻn vào phòng.", "gap": True, "recap": False},
        {"say": "Vị sếp mới thì bước dài, tự tin, ai cũng nhìn thấy: sải bước.", "show": "w2"},
        {"en": "The new boss strode into the room.", "vi": "Sếp mới sải bước vào phòng.", "gap": True, "recap": False},
        {"say": "Còn khi mời khách đi theo mình, người ta dùng một cụm lịch sự, cố định. Không ai mời khách đi rón rén.", "show": "w3"},
        {"en": "Please step this way.", "vi": "Xin mời đi lối này.", "gap": True},
        {"say": "Hai từ đầu chỉ cần nhận ra khi đọc. Điều đáng nhớ là cách chọn: nhìn chủ thể và dáng đi, không nhìn nơi chốn.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Trượt và vấp", "title": "slip, trip, skid, slide",
     "data": {"rows": FALL, "rule": "Người trượt chân trên mặt trơn: slip. Vấp vào vật cản: trip over. Bánh xe trượt: skid. Lướt đều trên mặt phẳng: slide."}, "lines": [
        {"say": "Tiếng Việt nói trượt cho cả người lẫn xe. Tiếng Anh tách ra. Người trượt chân trên sàn ướt: slip.", "show": "s1"},
        {"en": "Be careful not to slip on the wet floor.", "vi": "Cẩn thận kẻo trượt chân trên sàn ướt.", "gap": True},
        {"say": "Chân vướng vào một vật cản rồi ngã chúi về trước: vấp.", "show": "s2"},
        {"en": "He tripped over a cable.", "vi": "Anh ấy vấp phải sợi dây điện.", "gap": True},
        {"say": "Bánh xe mất độ bám trên mặt đường trơn: skid. Từ này thường nói về xe.", "show": "s3"},
        {"en": "The bus skidded on the icy road.", "vi": "Chiếc xe buýt trượt bánh trên đường đóng băng.", "gap": True},
        {"say": "Còn lướt đều trên một mặt phẳng, như trẻ con trượt trên băng: slide.", "show": "s4"},
        {"en": "The children slid across the ice.", "vi": "Lũ trẻ lướt trên mặt băng.", "gap": True, "recap": False},
        {"say": "Người trượt chân là slip. Vấp vào vật cản là trip over. Bánh xe trượt là skid. Lướt đều trên mặt phẳng là slide.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Bàn tay", "title": "grab, grasp, clutch",
     "data": {"rows": HANDS, "rule": "grab: chộp lấy nhanh, vội. grasp: nắm chắc (grasp an idea: hiểu một ý). clutch: giữ chặt, ôm chặt, thường vì sợ hay đau."}, "lines": [
        {"say": "Ba động từ cùng là cầm, nắm, nhưng khác nhau ở tốc độ và độ chặt. Từ thứ nhất: chộp lấy thật nhanh vì đang vội.", "show": "h1"},
        {"en": "He grabbed a sandwich on his way to the station.", "vi": "Anh ấy vồ lấy chiếc bánh mì trên đường ra ga.", "gap": True},
        {"say": "Từ thứ hai: nắm chắc tay, không để tuột. Từ này còn có nghĩa là hiểu được một ý.", "show": "h2"},
        {"en": "She grasped the rope with both hands.", "vi": "Cô ấy nắm chắc sợi dây bằng cả hai tay.", "gap": True, "recap": False},
        {"say": "Từ thứ ba: giữ chặt, ôm chặt, thường vì sợ hay vì đau.", "show": "h3"},
        {"en": "The boy clutched his teddy bear.", "vi": "Cậu bé ôm chặt con gấu bông.", "gap": True, "recap": False},
        {"say": "Chộp nhanh, vội là grab. Nắm chắc là grasp. Giữ chặt vì sợ hay vì đau là clutch.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Đi không cần đích", "title": "wander, roam, drift",
     "data": {"rows": ROAM, "rule": "wander: đi thơ thẩn, không có đích rõ. roam: đi khắp một vùng rộng. drift: trôi theo dòng nước hay gió."}, "lines": [
        {"say": "Ngày nghỉ, bạn đi dạo quanh phố cổ, không vội, không định trước sẽ đến đâu.", "show": "r1"},
        {"en": "We wandered around the old town for hours.", "vi": "Chúng tôi đi thơ thẩn quanh phố cổ hàng giờ liền.", "gap": True},
        {"say": "Đàn voi đi khắp cả một khu rừng rộng lớn. Người hay thú đều dùng được; điều cốt lõi là vùng đi rất rộng.", "show": "r2"},
        {"en": "Elephants roam freely in the national park.", "vi": "Voi đi lại tự do khắp vườn quốc gia.", "gap": True, "recap": False},
        {"say": "Chiếc thuyền không ai chèo, trôi theo dòng nước ra xa: trôi dạt.", "show": "r3"},
        {"en": "The boat drifted out to sea.", "vi": "Con thuyền trôi dạt ra biển.", "gap": True, "recap": False},
        {"say": "Đi thơ thẩn là wander. Đi khắp một vùng rộng là roam. Trôi theo nước hay gió là drift.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Luyện đọc", "title": "Đọc rõ âm cuối",
     "data": {"rows": ENDS, "rule": "Đọc rõ âm cuối: đuôi -ed sau âm vô thanh đọc là /t/ (clutched), riêng sau /t/ và /d/ thì đọc là /ɪd/ (accelerated). Động từ bất quy tắc: creep thành crept, stride thành strode."}, "lines": [
        {"say": "Học từ mới, hãy đọc rõ âm cuối. Đuôi quá khứ của động từ, đứng sau một âm không rung cổ họng, đọc là tờ, rất gọn. Riêng sau âm tờ hay âm đờ thì đọc thành ít, như trong accelerated.", "show": "n1"},
        {"en": "She clutched her bag.", "vi": "Cô ấy ôm chặt túi xách.", "gap": True, "recap": False},
        {"say": "Hai từ chỉ cần nhận ra có quá khứ bất quy tắc. Rón rén thành crept, cũng kết thúc bằng âm tờ.", "show": "n2"},
        {"en": "The cat crept towards the bird.", "vi": "Con mèo rón rén tiến về phía con chim.", "gap": True, "recap": False},
        {"say": "Sải bước thành strode, nguyên âm đổi hẳn.", "show": "n3"},
        {"en": "She strode across the hall.", "vi": "Cô ấy sải bước qua đại sảnh.", "gap": True, "recap": False},
        {"say": "Đọc rõ âm cuối, nhại lại người bản ngữ đến khi giống. Gặp động từ bất quy tắc, học luôn dạng quá khứ.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "grab", "lines": [{"say": "Giờ học từng từ. Từ thứ nhất: chộp lấy, vồ lấy."}]},
    {"kind": "word", "headword": "creep", "lines": [{"say": "Từ thứ hai, chỉ cần nhận ra: đi rón rén."}]},
    {"kind": "word", "headword": "stride", "lines": [{"say": "Từ thứ ba, chỉ cần nhận ra: sải bước."}]},
    {"kind": "word", "headword": "slip", "lines": [{"say": "Từ thứ tư: trượt chân."}]},
    {"kind": "word", "headword": "wander", "lines": [{"say": "Từ cuối: đi thơ thẩn."}]},
    {"kind": "recap", "lines": [
        {"say": "Kẻ trộm đi rón rén, sếp mới sải bước: hai người, hai động từ. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: buổi 2, lên, xuống, đến gần, tăng tốc.", "lines": [
        {"say": "Hết buổi một. Buổi hai học bốn động từ trang trọng về lên, xuống, đến gần và tăng tốc.", "show": "title"},
    ]},
]

SITTING_2 = [
    {"kind": "title", "hook": "Máy bay bay lên qua mây, rồi hạ xuống gần sân bay. Ngoài go up, go down, còn từ nào trang trọng hơn?", "lines": [
        {"say": "Máy bay cất cánh, bay lên qua những đám mây, rồi hạ dần về phía sân bay. Ngoài go up và go down, tiếng Anh trang trọng còn dùng những động từ nào?", "show": "hook"},
        {"say": "Buổi này học bốn động từ: đến gần, tăng tốc, đi lên, đi xuống, rồi ba lỗi thừa từ hay gặp."},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Một chuyến bay", "title": "ascend, descend, approach",
     "data": {"rows": FLIGHT, "rule": "ascend: đi lên; descend: đi xuống; hai từ trang trọng hơn go up, go down. Động từ approach: đến gần, đi thẳng với nơi đến, không cần to."}, "lines": [
        {"say": "Máy bay từ từ bay lên, xuyên qua mây. Từ này trang trọng hơn go up.", "show": "f1"},
        {"en": "The plane slowly ascended through the clouds.", "vi": "Máy bay từ từ bay lên xuyên qua những đám mây.", "gap": True},
        {"say": "Gần đến nơi, máy bay bắt đầu hạ độ cao. Từ này trang trọng hơn go down.", "show": "f2"},
        {"en": "The plane began to descend towards the airport.", "vi": "Máy bay bắt đầu hạ độ cao về phía sân bay.", "gap": True},
        {"say": "Lời thông báo quen thuộc trên tàu: tàu đang đến gần ga. Sau động từ này là nơi đến luôn, không cần giới từ.", "show": "f3"},
        {"en": "The train is now approaching the station.", "vi": "Tàu đang tiến vào ga.", "gap": True},
        {"say": "Đi lên là ascend, đi xuống là descend, trang trọng hơn go up và go down. Động từ đến gần là approach, không cần giới từ.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Tăng tốc", "title": "accelerate và velocity",
     "data": {"rows": SPEED, "rule": "accelerate: tăng tốc (= speed up), dùng được cả cho xu hướng khi viết. velocity: vận tốc; nhớ bằng chữ v trong công thức Vật lý."}, "lines": [
        {"say": "Một từ đã gặp ở tuần hai: tăng tốc. Chiếc xe tăng tốc khi nhập vào đường cao tốc.", "show": "a1"},
        {"en": "The car accelerated onto the motorway.", "vi": "Chiếc xe tăng tốc nhập vào đường cao tốc.", "gap": True},
        {"say": "Khi viết, từ này còn tả một xu hướng tăng nhanh hơn trước. Rất hợp với bài mô tả biểu đồ.", "show": "a2"},
        {"en": "Urban growth accelerated after 2010.", "vi": "Đô thị hóa tăng nhanh hơn sau năm 2010.", "gap": True},
        {"say": "Đi cùng tốc độ là danh từ vận tốc. Mẹo nhớ: trong môn Vật lý, vận tốc được ký hiệu bằng chính chữ cái đầu của từ này.", "show": "a3"},
        {"en": "The rocket reached a velocity of 11 kilometres per second.", "vi": "Tên lửa đạt vận tốc mười một ki lô mét mỗi giây.", "gap": True, "recap": False},
        {"say": "Tăng tốc là accelerate, dùng được cả cho xu hướng. Vận tốc là velocity, nhớ bằng ký hiệu của môn Vật lý.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "fix_pairs", "eyebrow": "Thừa từ", "title": "approach, ascend, descend",
     "data": {"rows": EXTRA, "rule": "Ba động từ đã chứa sẵn hướng đi: động từ approach không cần to (danh từ thì có: an approach to the problem), ascend không cần up, descend không cần down."}, "lines": [
        {"say": "Lỗi thứ nhất. Người Việt hay nói đến gần tới ga, nên thêm giới từ. Động từ này đi thẳng với nơi đến. Riêng danh từ, nghĩa là cách tiếp cận, thì vẫn có giới từ đi kèm.", "show": "x1"},
        {"en": "The train is approaching the station.", "vi": "Tàu đang đến gần ga.", "gap": True, "recap": False},
        {"say": "Lỗi thứ hai. Đi lên đã có nghĩa là lên, nên không thêm up.", "show": "x2"},
        {"en": "We ascended the mountain.", "vi": "Chúng tôi leo lên núi.", "gap": True},
        {"say": "Lỗi thứ ba. Đi xuống đã có nghĩa là xuống, nên không thêm down.", "show": "x3"},
        {"en": "The plane descended slowly.", "vi": "Máy bay hạ độ cao từ từ.", "gap": True},
        {"say": "Ba động từ này đã chứa sẵn hướng đi. Động từ approach không cần giới từ, ascend không cần up, descend không cần down.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "approach", "lines": [{"say": "Giờ học từng từ. Từ thứ nhất: đến gần."}]},
    {"kind": "word", "headword": "accelerate", "lines": [{"say": "Từ thứ hai: tăng tốc."}]},
    {"kind": "word", "headword": "ascend", "lines": [{"say": "Từ thứ ba: đi lên, bay lên."}]},
    {"kind": "word", "headword": "descend", "lines": [{"say": "Từ cuối: đi xuống, hạ xuống."}]},
    {"kind": "recap", "lines": [
        {"say": "Máy bay ascend khi lên, descend khi xuống, rồi approach sân bay. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: buổi 3, đi làm, điểm đến, tuyến đường.", "lines": [
        {"say": "Hết buổi hai. Buổi ba học các từ giao thông dùng nhiều nhất khi viết: đi làm mỗi ngày, điểm đến, tuyến đường, người đi bộ.", "show": "title"},
    ]},
]

SITTING_3 = [
    {"kind": "title", "hook": "Ngày nào cũng đi xe buýt đến công ty rồi về. Tiếng Anh gọi chuyến đi lặp lại này bằng động từ nào?", "lines": [
        {"say": "Ngày nào bạn cũng đi xe buýt từ nhà đến công ty, chiều lại về nhà. Tiếng Anh có một động từ cho chuyến đi lặp lại này. Đó là từ nào?", "show": "hook"},
        {"say": "Buổi này học bảy từ về giao thông: đi làm, điểm đến, tuyến đường, di cư, chỗ để chân, người đi bộ, hàng hóa."},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Đi làm mỗi ngày", "title": "commute, route, destination",
     "data": {"rows": DAILY, "rule": "commute to and from work: đi làm rồi về, lặp lại mỗi ngày. route: con đường từ nơi này đến nơi kia. destination: nơi đến cuối cùng. Vé khứ hồi: a return; vé một chiều: a single (Anh–Mỹ: round-trip ticket, one-way ticket)."}, "lines": [
        {"say": "Câu trả lời là một từ đã gặp ở tuần ba: commute. Nhớ cả cụm đi kèm trên bảng: đi rồi về, mỗi ngày.", "show": "m1"},
        {"en": "Many people commute to and from work by train.", "vi": "Nhiều người đi tàu đi làm rồi về nhà mỗi ngày.", "gap": True},
        {"say": "Con đường bạn chọn để đi từ nơi này đến nơi kia là tuyến đường.", "show": "m2"},
        {"en": "This is the quickest route to the airport.", "vi": "Đây là đường nhanh nhất ra sân bay.", "gap": True},
        {"say": "Nơi bạn muốn đến cuối cùng là điểm đến. Bài viết về du lịch rất hay dùng từ này.", "show": "m3"},
        {"en": "Da Nang is a popular tourist destination.", "vi": "Đà Nẵng là một điểm đến du lịch được ưa chuộng.", "gap": True},
        {"say": "Mua vé tàu ở nước Anh, vé khứ hồi gọi là return, vé một chiều là single. Người Mỹ thì nói round trip. Bài nghe phần một rất hay có hai từ này.", "show": "m4"},
        {"en": "A return to Oxford, please.", "vi": "Cho tôi một vé khứ hồi đi Oxford.", "gap": True, "recap": False},
        {"say": "Đi làm rồi về mỗi ngày là commute. Con đường đi là route. Nơi đến cuối cùng là destination. Vé khứ hồi là return, vé một chiều là single.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Chuyển đến nơi khác sống", "title": "migrate, emigrate, immigrate",
     "data": {"rows": MOVE, "rule": "migrate to: chuyển đến nơi khác (người, chim, thú). emigrate from: rời nước mình. immigrate to: đến định cư ở nước khác."}, "lines": [
        {"say": "Nhiều người trẻ rời quê lên thành phố tìm việc. Động từ này đi kèm giới từ chỉ nơi đến, dùng được cho cả chim, thú.", "show": "g1"},
        {"en": "Many young people migrate to cities to find work.", "vi": "Nhiều người trẻ chuyển lên thành phố để tìm việc.", "gap": True},
        {"say": "Nhìn từ đất nước mình rời đi, dùng emigrate, đi với from.", "show": "g2"},
        {"en": "His grandparents emigrated from Italy.", "vi": "Ông bà anh ấy rời Ý ra nước ngoài sinh sống.", "gap": True, "recap": False},
        {"say": "Nhìn từ đất nước đón người đến, dùng immigrate, thường kèm giới từ chỉ nơi đến.", "show": "g3"},
        {"en": "They immigrated to Canada in 2005.", "vi": "Họ nhập cư vào Canada năm 2005.", "gap": True, "recap": False},
        {"say": "Chuyển đến nơi khác là migrate. Rời nước mình là emigrate, đi kèm from. Đến định cư ở nước khác là immigrate.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Trên đường", "title": "pedestrian, passer-by, hiker, hitchhiker",
     "data": {"rows": ROAD, "rule": "pedestrian: người đi bộ, đối lập với xe. passer-by: người tình cờ đi ngang qua. hiker: người đi bộ đường dài. hitchhiker: người xin đi nhờ xe."}, "lines": [
        {"say": "Bốn người cùng đi trên đường. Người thứ nhất đi bộ, đối lập với người đi xe. Từ này rất hay gặp trong bài viết về đô thị.", "show": "o1"},
        {"en": "The city has built a new bridge for pedestrians and cyclists.", "vi": "Thành phố đã xây một cây cầu mới cho người đi bộ và người đi xe đạp.", "gap": True},
        {"say": "Người thứ hai chỉ tình cờ đi ngang qua đúng lúc có chuyện xảy ra.", "show": "o2"},
        {"en": "A passer-by called an ambulance.", "vi": "Một người qua đường đã gọi xe cứu thương.", "gap": True, "recap": False},
        {"say": "Người thứ ba đi bộ đường dài trên núi, để vui và để khỏe.", "show": "o3"},
        {"en": "Hikers love these mountain paths.", "vi": "Người đi bộ đường dài rất thích những con đường núi này.", "gap": True, "recap": False},
        {"say": "Người thứ tư đứng bên đường, giơ ngón cái, xin đi nhờ xe. Hai từ cuối chỉ khác nhau một phần đầu, nhưng nghĩa khác hẳn.", "show": "o4"},
        {"en": "We stopped to pick up a hitchhiker.", "vi": "Chúng tôi dừng xe cho một người đi nhờ lên.", "gap": True, "recap": False},
        {"say": "Người đi bộ là pedestrian. Người tình cờ đi ngang là passer-by. Đi bộ đường dài là hiker. Xin đi nhờ xe là hitchhiker.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "picture_cards", "eyebrow": "Chở người, chở hàng", "title": "legroom, cargo, load, steer",
     "data": {"rows": CARRY, "rule": "legroom: chỗ để chân, không đếm được. cargo: hàng chở trên tàu thủy, máy bay. load: thứ một chiếc xe đang chở. Cầm vô lăng: steer; lái máy bay: pilot."}, "lines": [
        {"say": "Ngồi ghế hạng phổ thông, đầu gối chạm ghế trước: không có nhiều chỗ để chân. Từ này không đếm được.", "show": "t1"},
        {"en": "There isn't much legroom in economy class.", "vi": "Hạng phổ thông không có nhiều chỗ để chân.", "gap": True},
        {"say": "Hàng hóa chở trên tàu thủy hay máy bay. Từ này gần nghĩa với freight của ngày bốn.", "show": "t2"},
        {"en": "The ship was carrying a cargo of rice.", "vi": "Con tàu chở một chuyến hàng gạo.", "gap": True},
        {"say": "Còn những gì một chiếc xe đang chở, người Anh hay gọi là load.", "show": "t3"},
        {"en": "The van was carrying a load of bricks.", "vi": "Chiếc xe tải nhỏ chở một xe gạch.", "gap": True, "recap": False},
        {"say": "Người cầm lái cũng có hai động từ. Cầm vô lăng xe hay bánh lái thuyền là steer. Lái máy bay là pilot.", "show": "t4"},
        {"en": "You steer a boat, but you pilot a plane.", "vi": "Lái thuyền là steer, còn lái máy bay là pilot.", "gap": True, "recap": False},
        {"say": "Chỗ để chân là legroom. Hàng trên tàu và máy bay là cargo, hàng trên xe là load. Cầm vô lăng là steer, lái máy bay là pilot.", "show": "rule"},
    ]},
    {"kind": "scene", "visual": "ref_table", "eyebrow": "Luyện đọc", "title": "Đọc khác cách viết",
     "data": {"rows": SAY, "rule": "route đọc /ruːt/ như root; quay đọc /kiː/ như key; pedestrian nhấn âm tiết thứ hai."}, "lines": [
        {"say": "Ba từ đọc khác hẳn cách viết. Từ tuyến đường, người Anh đọc giống root.", "show": "p1"},
        {"en": "Which route do you take to work?", "vi": "Bạn đi làm theo đường nào?", "gap": True, "recap": False},
        {"say": "Bến tàu chạy dọc theo bờ có cách viết rất lạ, nhưng đọc giống hệt key.", "show": "p2"},
        {"en": "The boats are tied up at the quay.", "vi": "Thuyền được buộc ở bến.", "gap": True, "recap": False},
        {"say": "Người đi bộ có bốn âm tiết. Nhấn vào âm tiết thứ hai.", "show": "p3"},
        {"en": "Watch out for pedestrians.", "vi": "Chú ý người đi bộ.", "gap": True, "recap": False},
        {"say": "Từ đọc khác cách viết thì nghe và nhại lại nhiều lần, đừng đoán theo mặt chữ.", "show": "rule"},
    ]},
    {"kind": "word", "headword": "commute", "lines": [{"say": "Giờ học từng từ. Từ thứ nhất: đi làm, đi học mỗi ngày."}]},
    {"kind": "word", "headword": "destination", "lines": [{"say": "Từ thứ hai: điểm đến."}]},
    {"kind": "word", "headword": "route", "lines": [{"say": "Từ thứ ba: tuyến đường."}]},
    {"kind": "word", "headword": "migrate", "lines": [{"say": "Từ thứ tư: chuyển đến nơi khác sống."}]},
    {"kind": "word", "headword": "legroom", "lines": [{"say": "Từ thứ năm: chỗ để chân."}]},
    {"kind": "word", "headword": "pedestrian", "lines": [{"say": "Từ thứ sáu: người đi bộ."}]},
    {"kind": "word", "headword": "cargo", "lines": [{"say": "Từ cuối: hàng hóa trên tàu, trên máy bay."}]},
    {"kind": "recap", "lines": [
        {"say": "Đi xe buýt đến công ty rồi về mỗi ngày: commute. Giờ nói lại các câu của buổi này. Nghe một câu, rồi nói to trong quãng nghỉ.", "show": "title"},
    ]},
    {"kind": "end", "next": "Tiếp theo: làm bài tập, rồi gõ hai câu của bạn.", "lines": [
        {"say": "Hết phần giảng của ngày năm. Bạn làm bài tập, rồi chọn năm đến mười từ bạn thích nhất và gõ hai câu về chuyện đi lại của chính bạn.", "show": "title"},
    ]},
]

S_WORDS = [
    ["grab", "creep", "stride", "slip", "wander"],
    ["approach", "accelerate", "ascend", "descend"],
    ["commute", "destination", "route", "migrate", "legroom", "pedestrian", "cargo"],
]

TITLES = [
    "Từ vựng nâng cao · chọn động từ theo người đi",
    "Từ vựng nâng cao · lên, xuống, đến gần, tăng tốc",
    "Từ vựng nâng cao · đi làm, điểm đến, tuyến đường",
]

LECTURES = [SITTING_1, SITTING_2, SITTING_3]

RUBRIC = None  # the vocabulary day has no speaking card; "Câu của tôi" keeps the default checklist


def reshape(sessions: list[dict]) -> list[dict]:
    """The three vocabulary sittings get their lecture and title; every other sitting is kept as built."""
    for i, lecture in enumerate(LECTURES):
        ses = sessions[i]
        words = [s["headword"] for s in lecture if s.get("kind") == "word"]
        assert words == S_WORDS[i], (i, words)
        assert sorted(words) == sorted(ses["vocab"]), (i, set(words) ^ set(ses["vocab"]))
        ses["lecture"] = lecture
        ses["title_vi"] = TITLES[i]
        assert len(ses["title_vi"]) <= 70
    return sessions
