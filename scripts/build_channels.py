"""유튜브 채널 서브 홈페이지(channels/*.html)를 만듭니다.
실행: python scripts/build_channels.py
- 골라 둔 영상과 소개 문구는 아래 CH에 있습니다. (한국어, 영어, 베트남어) 순서입니다.
- "최신 영상"은 유튜브가 채널마다 자동으로 만드는 쇼츠 재생목록을 재생하므로, 새 영상이 올라와도 고칠 것이 없습니다.
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_notes import ROOT, SITE, FAV, LOGO, ADS, esc

UI = {
    "about": ("소개", "About", "Giới thiệu"), "posts": ("글", "Articles", "Bài viết"), "contact": ("문의", "Contact", "Liên hệ"),
    "privacy": ("개인정보처리방침", "Privacy", "Quyền riêng tư"), "terms": ("이용약관", "Terms", "Điều khoản"),
    "brand": ("봄날노트", "Bomnal Note", "Bomnal Note"), "chs": ("유튜브 채널", "YouTube channels", "Kênh YouTube"),
    "sub": ("유튜브에서 구독하기", "Subscribe on YouTube", "Đăng ký trên YouTube"),
    "pick": ("먼저 볼 만한 영상", "Start with these", "Nên xem trước"),
    "pickd": ("누르면 이 자리에서 바로 재생됩니다.", "Tap one to play it right here.", "Nhấn vào video để xem ngay tại đây."),
    "latest": ("최신 영상", "Latest videos", "Video mới nhất"),
    "latestd": ("새 영상은 거의 매일 저녁 6시(베트남 시간, 한국 시간 저녁 8시)에 올라옵니다. 여기에는 가장 최근 영상부터 나옵니다.",
                "New videos go up almost every day at 6 p.m. Vietnam time (11:00 UTC). The newest one plays first.",
                "Video mới lên sóng gần như mỗi ngày lúc 18 giờ. Video mới nhất được phát trước."),
    "latestb": ("최신 영상 재생", "Play the latest", "Phát video mới nhất"),
    "how": ("이렇게 만듭니다", "How it is made", "Cách thực hiện"),
    "others": ("다른 채널", "Other channels", "Kênh khác"),
    "enter": ("채널 둘러보기", "Explore the channel", "Khám phá kênh"),
}

CH = [
 dict(slug="rank-the-planet", cls="rtp", name="Rank the Planet", handle="baeduong", uc="UCwlX3ubUS8YogM-2D6e20Ug",
  tag=("모든 나라를 숫자로 줄 세웁니다", "Every country, ranked by numbers", "Xếp hạng mọi quốc gia bằng con số"),
  desc=("전기, 인구, 키, 여권, 빅맥 값까지. 세계 여러 나라를 1분 안에 숫자로 비교하는 채널입니다. 우리나라는 몇 위일지 먼저 짐작해 보세요.",
        "Electricity, population, height, passports, even the price of a Big Mac. Countries compared by numbers in under a minute. Guess where yours lands first.",
        "Điện, dân số, chiều cao, hộ chiếu, cả giá một chiếc Big Mac. So sánh các quốc gia bằng con số trong chưa đầy một phút. Hãy đoán thứ hạng của nước bạn trước nhé."),
  how=[("숫자는 세계은행, IMF, FAO, Our World in Data 같은 공개 통계에서 가져옵니다.", "Figures come from public statistics such as the World Bank, IMF, FAO and Our World in Data.", "Số liệu lấy từ các nguồn thống kê công khai như Ngân hàng Thế giới, IMF, FAO và Our World in Data."),
       ("몇 나라를 비교했는지, 어느 해의 자료인지 영상 안에 적습니다.", "Each video states how many countries are compared and which years the data covers.", "Mỗi video ghi rõ so sánh bao nhiêu nước và dữ liệu của năm nào."),
       ("나라마다 집계 방식이 다르면 그 차이도 함께 밝힙니다.", "When countries count things differently, the video says so.", "Khi cách thống kê giữa các nước khác nhau, video sẽ nói rõ.")],
  vids=[
   ("OYIWBh2vpEc", "oardefault", ("중국 vs 미국, 누가 전기를 더 많이 만들까?", "China vs USA: who makes more electricity?", "Trung Quốc và Mỹ: nước nào sản xuất nhiều điện hơn?"),
    ("1985년에는 미국이 6.5배였습니다. 2010년에 순위가 뒤집힙니다.", "In 1985 the USA made 6.5 times as much. In 2010 the order flips.", "Năm 1985, Mỹ sản xuất gấp 6,5 lần. Đến năm 2010, thứ tự đảo ngược.")),
   ("YcKXR89boyM", "oar2", ("인도보다 무거우려면 몇 나라가 필요할까?", "How many countries does it take to outweigh India?", "Cần bao nhiêu nước để nặng hơn Ấn Độ?"),
    ("인구가 적은 나라부터 저울에 올립니다. 100개국을 올려도 인도의 21%입니다.", "The least populous countries go on the scale first. A hundred of them reach only 21% of India.", "Đặt lên cân từ nước ít dân nhất. 100 nước cộng lại mới bằng 21% dân số Ấn Độ.")),
   ("Fy_xcV_iAiQ", "oar2", ("커피를 가장 많이 만드는 나라", "The biggest coffee producers", "Những nước sản xuất cà phê nhiều nhất"),
    ("1961년 4,100톤이던 베트남은 1999년에 세계 2위가 됩니다.", "Vietnam goes from 4,100 tonnes in 1961 to world number two in 1999.", "Việt Nam từ 4.100 tấn năm 1961 vươn lên thứ hai thế giới năm 1999.")),
   ("WLItd04zEHU", "oar2", ("숲이 늘어난 나라, 줄어든 나라", "Where forests grew and where they shrank", "Nơi rừng tăng lên, nơi rừng mất đi"),
    ("고른 18개국의 변화입니다. 베트남은 국토의 30.3%에서 47.1%로 늘었습니다.", "Eighteen selected countries. Vietnam's forest cover rises from 30.3% to 47.1% of its land.", "18 nước được chọn. Độ che phủ rừng của Việt Nam tăng từ 30,3% lên 47,1%.")),
   ("MZM2-Wug8sY", "oardefault", ("인도가 중국을 앞지른 해", "The year India passed China", "Năm Ấn Độ vượt Trung Quốc"),
    ("1950년부터 2026년까지, 인구가 가장 많은 나라의 순위입니다.", "The world's most populous countries from 1950 to 2026.", "Bảng xếp hạng các nước đông dân nhất từ 1950 đến 2026.")),
   ("pmnskeNO-Zg", "oar2", ("세계 경제 규모 65년을 60초로", "65 years of the biggest economies in 60 seconds", "65 năm các nền kinh tế lớn nhất trong 60 giây"),
    ("1960년부터 2025년까지 경제 대국의 자리가 어떻게 바뀌었는지 봅니다.", "Watch the largest economies trade places from 1960 to 2025.", "Xem các nền kinh tế lớn đổi ngôi từ 1960 đến 2025.")),
   ("kjDoQwOYTkI", "oardefault", ("내 여권으로 몇 나라를 갈 수 있을까?", "How far does your passport go?", "Hộ chiếu của bạn đi được bao nhiêu nước?"),
    ("2026년 기준, 비자 없이 싱가포르는 193곳, 아프가니스탄은 22곳입니다.", "Visa-free in 2026: 193 destinations for Singapore, 22 for Afghanistan.", "Miễn thị thực năm 2026: Singapore 193 điểm đến, Afghanistan 22.")),
   ("2R5kWY5Zi64", "oar2", ("최저임금 1시간으로 빅맥 몇 개?", "One hour of minimum wage in Big Macs", "Một giờ lương tối thiểu mua được mấy Big Mac?"),
    ("호주는 3.1개, 브라질은 0.3개. 환율 없이 그 나라 시급과 빅맥 값으로만 계산했습니다.", "Australia gets 3.1, Brazil 0.3. Local wage divided by local price, so no exchange rates.", "Úc được 3,1 chiếc, Brazil 0,3. Lấy lương chia cho giá tại chỗ, không cần tỷ giá.")),
  ]),
 dict(slug="your-brain-lies", cls="ybl", name="Your Brain Lies", handle="YourBrainLies-v9v", uc="UCEa997ToTSP0Ae9a56x19Tg",
  tag=("뇌가 속는 순간을 잡아냅니다", "Catch your brain in the act", "Bắt quả tang bộ não đang đánh lừa bạn"),
  desc=("착시, 기억력, 다른 하나 찾기, 함정 질문. 짧은 테스트를 풀고 왜 틀렸는지 과학으로 알아보는 채널입니다.",
        "Illusions, memory, odd one out, trick questions. Take a short test, get it wrong, then learn the science of why.",
        "Ảo giác, trí nhớ, tìm điểm khác biệt, câu hỏi bẫy. Làm một bài thử ngắn, trả lời sai, rồi tìm hiểu lý do khoa học."),
  how=[("한 영상에 문제가 서너 개 있고, 뒤로 갈수록 어려워집니다.", "Each video has three or four rounds that get harder.", "Mỗi video có ba bốn câu, càng về sau càng khó."),
       ("정답을 보여 준 뒤, 뇌가 왜 그렇게 보았는지 짧게 설명합니다.", "After the answer comes a short note on why your brain saw it that way.", "Sau đáp án là phần giải thích ngắn vì sao não bạn thấy như vậy."),
       ("설명은 심리학과 시각 연구 자료에서 확인한 내용으로 씁니다.", "Explanations are checked against psychology and vision research.", "Phần giải thích được đối chiếu với nghiên cứu tâm lý học và thị giác.")],
  vids=[
   ("1DVXcPsVZQs", "oardefault", ("5초 안에 슬픈 얼굴 찾기", "Can you find the sad face in 5 seconds?", "Tìm khuôn mặt buồn trong 5 giây"),
    ("웃는 얼굴 사이의 슬픈 얼굴, 1 사이의 7, 혼자 다르게 꺾인 화살표를 찾습니다.", "A sad face among smiles, a 7 among 1s, one arrow that turns the other way.", "Mặt buồn giữa những mặt cười, số 7 giữa các số 1, mũi tên rẽ khác hướng.")),
   ("JGoY6ZvguvE", "oar2", ("성냥 1개로 가장 큰 수 만들기", "Move 1 match, make the biggest number", "Di chuyển 1 que diêm để được số lớn nhất"),
    ("하나만 옮길 수 있습니다. 마지막 문제는 549입니다.", "You may move only one. The last round is 549.", "Chỉ được chuyển một que. Câu cuối là 549.")),
   ("F0V5apwMGNA", "oar2", ("무엇이 바뀌었을까?", "Can you spot what changed?", "Bạn có nhận ra điều gì thay đổi?"),
    ("도형이 12개, 16개, 20개로 늘어납니다. 그중 달라진 하나를 찾아보세요.", "Twelve shapes, then sixteen, then twenty. One of them changes.", "12 hình, rồi 16, rồi 20. Một hình trong đó đã thay đổi.")),
   ("8hnyXCT8Y1Y", "oardefault", ("쉬운데 자꾸 틀리는 질문 4개", "4 easy questions that trick your brain", "4 câu hỏi dễ đánh lừa não bạn"),
    ("2등을 추월하면 몇 등일까요? 빨리 답할수록 틀리기 쉽습니다.", "You overtake the person in second place. What place are you in?", "Bạn vượt qua người đứng thứ hai. Bạn đang đứng thứ mấy?")),
   ("9dIewZ2XoQU", "oar2", ("사각형 8개를 기억할 수 있나요?", "Can you remember 8 squares?", "Bạn nhớ được 8 ô vuông không?"),
    ("잠깐 보인 주황색 칸의 자리를 기억합니다. 4개에서 시작해 8개까지 늘어납니다.", "Hold the orange squares in your head. It starts with 4 and ends with 8.", "Ghi nhớ vị trí các ô màu cam. Bắt đầu với 4 ô và kết thúc với 8 ô.")),
   ("puwCk3hnh9c", "oar2", ("성냥 1개를 옮겨 식을 바로잡기", "Move 1 match to fix it", "Di chuyển 1 que diêm cho đúng"),
    ("3+4=9, 6+2=1, 3+7=2. 하나씩만 옮기면 모두 맞는 식이 됩니다.", "3+4=9, 6+2=1, 3+7=2. One move makes each of them true.", "3+4=9, 6+2=1, 3+7=2. Chỉ một lần chuyển là mỗi phép tính đều đúng.")),
   ("1YeBaoeA910", "oar2", ("어느 도형이 더 클까?", "Which shape is bigger?", "Hình nào lớn hơn?"),
    ("야스트로, 쵤너, 동시 대비 착시. 크기와 기울기, 밝기를 차례로 속입니다.", "Jastrow, Zöllner and simultaneous contrast fool you on size, angle and brightness.", "Jastrow, Zöllner và tương phản đồng thời đánh lừa bạn về kích thước, góc và độ sáng.")),
   ("wd9lhzxlIdw", "oardefault", ("어느 선이 더 길까?", "Which line is longer?", "Đường nào dài hơn?"),
    ("뮐러-라이어, 폰조, 헤링. 이름난 고전 착시 세 가지를 한 번에 봅니다.", "Müller-Lyer, Ponzo and Hering: three classic illusions in one go.", "Müller-Lyer, Ponzo và Hering: ba ảo giác kinh điển trong một video.")),
  ]),
 dict(slug="biet-doi-ban-do-viet", cls="bdv", name="Biệt Đội Bản Đồ Việt", handle="bietdoibandoviet", uc="UC3iWd8s4haRBiHhkTNDXovg",
  tag=("지도로 보는 베트남 이야기", "Vietnam's story, told on maps", "Khám phá Việt Nam qua từng tấm bản đồ"),
  desc=("베트남의 역사와 지리를 지도 위에서 1분 안팎으로 풀어 주는 베트남어 채널입니다. 전투가 벌어진 곳, 나라의 경계, 도시 사이의 거리를 눈으로 따라갑니다.",
        "A Vietnamese-language channel that tells the history and geography of Vietnam on maps, about a minute at a time: where battles were fought, how borders moved, how far apart cities really are.",
        "Lịch sử và địa lý Việt Nam kể trên bản đồ, mỗi video khoảng một phút: trận đánh diễn ra ở đâu, ranh giới thay đổi thế nào, các thành phố thật sự cách nhau bao xa."),
  how=[("고대 영토의 범위처럼 확실하지 않은 것은 추정이라고 밝힙니다.", "Uncertain things, such as the extent of ancient territories, are labelled as estimates.", "Những điều chưa chắc chắn, như phạm vi lãnh thổ cổ, được ghi rõ là ước tính."),
       ("전해 오는 이야기는 역사 기록과 구분해 전설이라고 알려 줍니다.", "Legends are named as legends and kept apart from the historical record.", "Truyền thuyết được nói rõ là truyền thuyết, tách khỏi sử liệu."),
       ("내레이션과 화면 글자는 베트남어입니다. 유튜브 자동 번역 자막을 켜면 다른 언어로도 볼 수 있습니다.", "Narration and on-screen text are in Vietnamese. YouTube's auto-translated captions can help where they are available.", "Lời dẫn và chữ trên màn hình bằng tiếng Việt.")],
  vids=[
   ("50dN60w1GEo", "oardefault", ("호찌민시는 하노이와 싱가포르 중 어디에 더 가까울까?", "Is Ho Chi Minh City closer to Hanoi or to Singapore?", "TP. Hồ Chí Minh gần Hà Nội hơn hay gần Singapore hơn?"),
    ("지도 위에 직선을 긋고 재어 봅니다. 하노이와 홍콩도 비교합니다.", "Draw a straight line and measure. Then try Hanoi and Hong Kong.", "Kẻ một đường thẳng rồi đo. Sau đó thử với Hà Nội và Hồng Kông.")),
   ("oxQCKomhZwo", "oar2", ("바닷물이 120m 빠지면 베트남은 어디까지 이어질까?", "If the sea fell 120 m, how far would Vietnam reach?", "Nếu nước biển rút 120 m, Việt Nam sẽ nối liền tới đâu?"),
    ("약 2만 년 전처럼 바다가 낮아지면 드러나는 땅, 순다를 봅니다.", "Meet Sunda, the land exposed when seas were that low about 20,000 years ago.", "Gặp lại vùng đất Sunda, lộ ra khi biển thấp như khoảng 20.000 năm trước.")),
   ("IMEaLgbAxrI", "oar2", ("꽝쭝은 어떻게 5일 만에 청군을 이겼을까?", "How did Quang Trung defeat the Qing army in 5 days?", "Làm sao Quang Trung đánh tan quân Thanh chỉ trong 5 ngày?"),
    ("1789년, 다섯 갈래로 나누어 탕롱으로 향한 행군을 따라갑니다.", "Follow the five-pronged march on Thăng Long in 1789.", "Theo năm đạo quân tiến về Thăng Long năm 1789.")),
   ("hCOpP3R7uC0", "oar2", ("핀란드는 왜 지도에서 5배나 커 보일까?", "Why does Finland look five times bigger on the map?", "Phần Lan rộng bằng Việt Nam, sao trên bản đồ to gấp 5 lần?"),
    ("실제 넓이는 베트남과 비슷합니다. 메르카토르 도법의 비밀을 봅니다.", "Its real area is close to Vietnam's. The Mercator projection does the rest.", "Diện tích thật gần bằng Việt Nam. Phần còn lại là do phép chiếu Mercator.")),
   ("Wl7BLwNfjN8", "oar2", ("작은 나라 몇 개를 모아야 베트남이 될까?", "How many tiny countries fill Vietnam?", "Bao nhiêu nước nhỏ lấp đầy Việt Nam?"),
    ("바티칸부터 차례로 모래처럼 부어 331,340km²를 채웁니다.", "Starting with Vatican City, countries pour in like sand until 331,340 km² is full.", "Bắt đầu từ Vatican, đổ từng nước như đổ cát cho đầy 331.340 km².")),
   ("wu6tpYN4uS0", "oar2", ("작은 강 하나가 나라를 나눈 이유", "Why did one small river divide a country?", "Vì sao một dòng sông nhỏ lại chia đôi cả đất nước?"),
    ("1954년 제네바 협정과 북위 17도선, 벤하이강 이야기입니다.", "The 1954 Geneva Accords, the 17th parallel and the Bến Hải river.", "Hiệp định Genève 1954, vĩ tuyến 17 và sông Bến Hải.")),
   ("pWnffxouJRw", "oar2", ("쇠뇌 하나 때문에 나라를 잃었다는 이야기", "The crossbow that cost a kingdom", "Vì sao một chiếc lẫy nỏ lại làm mất cả một đất nước?"),
    ("안즈엉브엉과 세 겹의 꼬로아성, 그리고 신비한 쇠뇌의 전설입니다.", "An Dương Vương, the three rings of Cổ Loa and the legend of the magic crossbow.", "An Dương Vương, thành Cổ Loa ba vòng và truyền thuyết nỏ thần.")),
   ("5gt2hb24hkM", "oar2", ("두 자매의 봉기에 65개 성이 함께하다", "Two sisters, 65 citadels", "Năm 40, hai người phụ nữ khiến 65 thành cùng nổi dậy?"),
    ("서기 40년, 하이바쯩(쯩 자매)의 봉기가 번져 나간 길을 봅니다.", "How the Trưng sisters' uprising spread in the year 40.", "Cuộc khởi nghĩa Hai Bà Trưng lan rộng ra sao.")),
  ]),
]

FONTS = "https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@700&family=Noto+Sans+KR:wght@400;500;700;900&family=Noto+Serif+KR:wght@500;600&family=Inter:wght@500;700;900&family=EB+Garamond:wght@500;600&family=IBM+Plex+Mono:wght@500&family=Be+Vietnam+Pro:wght@400;500;700;800&display=swap"

CSS = """
:root{color-scheme:dark;--bg:#0d0c10;--ink:#f3eee9;--mut:#a59d96;--line:#25222b;--pink:#f08aa6}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.75 "Noto Sans KR",system-ui,sans-serif;overflow-wrap:anywhere;overflow-x:clip}
:root[lang=ko] body{word-break:keep-all}
h1,h2,h3,p{margin:0}h1,h2,h3{line-height:1.18;text-wrap:balance}
a{color:inherit;text-underline-offset:3px}a:focus-visible,button:focus-visible,select:focus-visible{outline:3px solid var(--fx,#f08aa6);outline-offset:3px;border-radius:4px}
.w{max-width:1120px;margin:0 auto;padding:0 max(5vw,16px)}
header.top{position:sticky;top:0;z-index:10;background:rgba(13,12,16,.94);color:#f3eee9;border-bottom:1px solid #25222b}
header.top .w{display:flex;align-items:center;gap:18px;min-height:60px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font:700 19px "Gowun Batang",serif;white-space:nowrap}.logo svg{width:24px;height:24px}
.top nav{margin-left:auto;display:flex;gap:18px;font-size:15px;color:#a59d96}.top nav a{text-decoration:none;white-space:nowrap}.top nav a:hover{color:#f3eee9}
.top select{background:#141218;color:#f3eee9;border:1px solid #37333f;border-radius:8px;min-height:40px;padding:0 8px;font:15px "Noto Sans KR",sans-serif}
@media(max-width:680px){.top nav a.h{display:none}}@media(max-width:480px){.top nav{display:none}.top select{margin-left:auto}}
footer{background:#0d0c10;color:#a59d96;border-top:1px solid #25222b;padding:26px 0 44px;font-size:14px}
footer .w{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}footer nav{display:flex;flex-wrap:wrap;gap:6px 18px}footer a{text-decoration:none}footer a:hover{color:#f3eee9}

/* 채널별 옷: 각 채널 영상의 실제 화면 색과 글꼴 */
.rtp{--bg:#eaeffa;--card:#fff;--ink:#0f1626;--mut:#4c5873;--line:#cbd5ea;--fx:#d6323b;--btn:#d6323b;--bt:#fff;--hf:"Inter","Noto Sans KR",sans-serif;--hw:900}
.ybl{--bg:#f3efe6;--card:#faf8f2;--ink:#1b1a18;--mut:#625d53;--line:#d5cebf;--fx:#bd4120;--btn:#1b1a18;--bt:#f3efe6;--hf:"EB Garamond","Noto Serif KR",serif;--hw:600}
.bdv{--bg:#071523;--card:#0e2236;--ink:#f3f7fb;--mut:#a3b6c9;--line:#22405c;--fx:#ffd23c;--btn:#ffd23c;--bt:#14202c;--hf:"Be Vietnam Pro","Noto Sans KR",sans-serif;--hw:800}
.rtp,.ybl,.bdv{background:var(--bg);color:var(--ink)}
.rtp h1,.rtp h2,.rtp h3,.ybl h1,.ybl h2,.ybl h3,.bdv h1,.bdv h2,.bdv h3{font-family:var(--hf);font-weight:var(--hw)}
.rtp h1,.rtp h2{letter-spacing:-.025em}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border:0;border-radius:10px;background:var(--btn);color:var(--bt);font:700 16px "Noto Sans KR",sans-serif;text-decoration:none;cursor:pointer}
.btn:hover{filter:brightness(1.1)}.ybl .btn{border-radius:0}

/* 채널 첫 화면 */
.hero{padding:clamp(36px,6vw,76px) 0 clamp(40px,6vw,80px)}
.hero .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,6vw,80px);align-items:center}
.crumb{font-size:14px;color:var(--mut);margin-bottom:18px}
.hero h1{font-size:clamp(42px,7vw,80px);line-height:1.02}.ybl .hero h1{font-size:clamp(48px,7.6vw,88px)}.bdv .hero h1{font-size:clamp(38px,5.8vw,66px);line-height:1.1}
.hero .tag{font-size:clamp(19px,2.2vw,23px);font-weight:700;margin-top:18px;text-wrap:balance}.ybl .hero .tag{font-family:var(--hf);font-weight:500;color:var(--fx);font-size:clamp(21px,2.5vw,27px)}
.hero .d{color:var(--mut);margin:14px 0 26px;max-width:34em}
@media(max-width:820px){.hero .w{grid-template-columns:1fr}}

/* Rank the Planet: 실제 값에 비례하는 막대 대결 */
.duel{background:var(--card);border-radius:18px;padding:26px 26px 20px}
.duel b.y{display:block;font:900 clamp(40px,5vw,56px)/1 Inter,sans-serif;text-align:center;margin-bottom:18px}
.duel .b{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;align-items:end;height:250px}
.duel .b div{display:flex;flex-direction:column;justify-content:flex-end;height:100%;text-align:center}
.duel .n{font:900 clamp(22px,3vw,30px)/1.2 Inter,sans-serif;font-variant-numeric:tabular-nums}
.duel i{display:block;border-radius:8px 8px 0 0;background:var(--c);transform-origin:bottom;animation:up .9s cubic-bezier(.2,.8,.2,1) both}
.duel .b span{font-weight:700;background:var(--c);color:#fff;padding:0 0 8px}
.duel small{display:block;color:var(--mut);font-size:13.5px;margin-top:14px}
@keyframes up{from{transform:scaleY(0)}}

/* Your Brain Lies: 직접 풀어 보는 문제 */
.quiz{border:1px solid var(--ink);background:var(--card);padding:20px 22px 22px}
.quiz .r{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid var(--fx);padding-bottom:8px;font:500 14px "IBM Plex Mono","Noto Sans KR",monospace}
.quiz .q{font:600 clamp(24px,3vw,32px)/1.25 var(--hf);text-align:center;margin:18px 0 12px}
.gr{display:grid;grid-template-columns:repeat(9,1fr)}
.gr button{border:0;background:none;color:inherit;font:500 clamp(19px,2.3vw,25px)/1 "IBM Plex Mono",monospace;padding:0;height:clamp(34px,4vw,40px);cursor:pointer}
.gr.off button{color:transparent;background:radial-gradient(circle,var(--line) 3px,transparent 4px);cursor:default}
.gr button.hit{background:var(--fx);color:#fff}
.quiz .f{display:flex;justify-content:space-between;align-items:center;gap:14px;margin-top:16px;min-height:52px}.quiz .f p{color:var(--mut);font-size:15.5px}
.quiz .btn{flex:none}

/* Biệt Đội: 같은 축척으로 그린 두 거리 */
.dist{border:1px solid var(--line);border-radius:18px;background:var(--card);padding:26px}
.dist h2{font-size:clamp(20px,2.4vw,25px);margin-bottom:22px}
.dist .l{margin:0 0 24px}.dist .l p{display:flex;justify-content:space-between;gap:12px;font-weight:700}
.dist .l b{font:800 22px "Be Vietnam Pro",sans-serif;color:var(--c);white-space:nowrap}
.dist .l i{display:block;position:relative;height:16px;margin-top:8px;width:var(--v);background:linear-gradient(var(--c),var(--c)) 0 50%/100% 4px no-repeat;animation:rt 1s ease-out both;transform-origin:left}
.dist .l i::before,.dist .l i::after{content:"";position:absolute;top:0;width:16px;height:16px;border-radius:50%;background:var(--card);border:4px solid var(--c)}.dist .l i::before{left:0}.dist .l i::after{right:0}
.dist small{color:var(--mut);font-size:13.5px;display:block}
@keyframes rt{from{transform:scaleX(0)}}

/* 영상 목록 */
.sec{padding:clamp(40px,6vw,76px) 0;border-top:1px solid var(--line)}
.sec h2{font-size:clamp(29px,4vw,44px)}.sec .sd{color:var(--mut);margin-top:10px;max-width:44em}
.vs{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:34px 22px;margin-top:30px;list-style:none;padding:0}
.th{display:block;position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;background:var(--line)}.ybl .th{border-radius:0;outline:1px solid var(--line)}
.th img,.th iframe{width:100%;height:100%;object-fit:cover;display:block;border:0}
.th::after{content:"";position:absolute;left:12px;bottom:12px;width:46px;height:46px;border-radius:50%;background:var(--btn) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M9 6.5v11l9-5.5z' fill='BT'/%3E%3C/svg%3E") center/24px no-repeat;transition:transform .15s}
.bdv .th::after{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M9 6.5v11l9-5.5z' fill='%2314202c'/%3E%3C/svg%3E")}
.th:hover::after{transform:scale(1.12)}.th.on::after{display:none}
.vs h3{font-size:19px;line-height:1.35;margin-top:14px}.ybl .vs h3{font-size:22px}
.vs p{color:var(--mut);font-size:15px;line-height:1.65;margin-top:6px}
@media(max-width:560px){.vs{grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 14px}.vs h3{font-size:16.5px}.ybl .vs h3{font-size:19px}.vs p{font-size:14.5px}}
.lt .w{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}
.lt .th{background:var(--card);text-decoration:none}.nm{display:block;padding:26px 24px;font:var(--hw) 42px/1.06 var(--hf)}
.lt .btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.alt{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink)}
.how{margin:34px 0 0;padding:22px 0 0;border-top:1px solid var(--line)}.how h3{font-size:21px;margin-bottom:10px}.how ul{margin:0;padding-left:1.2em;color:var(--mut)}.how li{margin:6px 0}
@media(max-width:720px){.lt .w{grid-template-columns:1fr}.lt .th{max-width:280px}}
.ot .g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:24px}
.ot .g a{display:block;padding:24px;border-radius:16px;text-decoration:none;border:1px solid var(--line)}.ot .g h3{font-size:25px}.ot .g p{color:var(--mut);margin-top:6px}.ot .g a:hover h3{text-decoration:underline;text-decoration-thickness:2px}
@media(max-width:620px){.ot .g{grid-template-columns:1fr}}

/* 채널 모음 */
.hub-h{padding:clamp(40px,7vw,84px) 0 clamp(28px,4vw,48px)}.hub-h h1{font:700 clamp(40px,6.4vw,72px)/1.1 "Gowun Batang",serif}
.hub-h p.d{color:var(--mut);font-size:clamp(17px,1.8vw,20px);max-width:36em;margin-top:18px}
.ch{display:block;text-decoration:none;overflow:hidden}
.ch .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(24px,5vw,72px);align-items:center;min-height:430px}
.ch .t{padding:44px 0}.ch h2{font-size:clamp(36px,5.2vw,62px);line-height:1.06}.ch.ybl h2{font-size:clamp(40px,5.8vw,68px)}.ch.bdv h2{font-size:clamp(32px,4.4vw,52px);line-height:1.14}
.ch .tag{font-weight:700;font-size:19px;margin-top:14px}.ch .d{color:var(--mut);margin:8px 0 24px}
.fan{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;align-self:stretch;align-items:center;height:430px}
.fan img{width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;border-radius:12px;box-shadow:0 10px 30px #0003;transition:transform .35s}.ybl .fan img{border-radius:0}
.fan img:nth-child(1){transform:translateY(46px)}.fan img:nth-child(3){transform:translateY(-46px)}
.ch:hover .fan img{transform:none}
@media(max-width:820px){.ch .w{grid-template-columns:1fr;gap:0;min-height:0}.ch .t{padding:40px 0 22px}.fan{height:auto;padding-bottom:36px;gap:10px}.fan img:nth-child(n){transform:none}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
""".replace("BT", "white")

JS = """
{const T=__T__,L=['ko','en','vi'],sel=document.getElementById('langSel');
const ck=()=>{const m=document.cookie.match(/(?:^|;\\s*)bnLang=([^;]+)/);return m?decodeURIComponent(m[1]):null};
let cur='ko';
window.tr=k=>T[k][L.indexOf(cur)];
function apply(c){cur=c;document.documentElement.lang=c;sel.value=c;document.querySelectorAll('[data-i]').forEach(e=>{if(T[e.dataset.i])e.textContent=tr(e.dataset.i)});document.title=tr('title');document.dispatchEvent(new Event('lang'))}
/* 이 페이지는 3개 언어입니다. 다른 언어를 고른 방문자에게는 영어로 보여 주되, 저장된 선택은 바꾸지 않습니다. */
sel.addEventListener('change',()=>{apply(sel.value);try{localStorage.setItem('bnLang',cur)}catch(e){}if(location.hostname.endsWith('bomnalnote.com'))document.cookie='bnLang='+cur+';domain=.bomnalnote.com;path=/;max-age=31536000;SameSite=Lax;Secure'});
let c=new URLSearchParams(location.search).get('lang')||ck();if(!c){try{c=localStorage.getItem('bnLang')}catch(e){}}c=c||navigator.language||'ko';
apply(L.find(l=>c.toLowerCase().startsWith(l))||'en');
/* 영상: 누를 때만 유튜브 재생기를 불러옵니다. 하나를 켜면 먼저 켠 것은 닫습니다. */
let open=null;
document.querySelectorAll('.th[data-src]').forEach(a=>a.addEventListener('click',e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||a.classList.contains('on'))return;e.preventDefault();
 if(open){open.a.innerHTML=open.h;open.a.classList.remove('on')}open={a,h:a.innerHTML};
 const f=document.createElement('iframe');f.src=a.dataset.src;f.title=a.getAttribute('aria-label')||'YouTube';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';
 a.replaceChildren(f);a.classList.add('on')}));
const lb=document.getElementById('latestBtn');if(lb)lb.addEventListener('click',()=>{const a=document.getElementById('latest');if(!a.classList.contains('on'))a.click();a.scrollIntoView({block:'center'})});
}
"""

QUIZ_JS = """
{const g=document.getElementById('gr'),m=document.getElementById('qm'),b=document.getElementById('qb'),c=document.getElementById('qc');let t0,ans,tm,st='idle',sec='';
const show=()=>{m.textContent=tr('q_'+st).replace('{s}',sec);b.textContent=tr(st==='idle'?'q_start':'q_again');b.style.visibility=st==='run'?'hidden':'visible'};
function draw(){g.replaceChildren(...Array.from({length:72},(_,i)=>{const x=document.createElement('button');x.type='button';x.textContent=i===ans?'8':'3';x.tabIndex=st==='run'?0:-1;x.addEventListener('click',()=>{if(st==='run'&&i===ans)end('won')});return x}))}
function end(s){clearInterval(tm);sec=((performance.now()-t0)/1000).toFixed(1);st=s;g.children[ans].classList.add('hit');show()}
b.addEventListener('click',()=>{ans=Math.floor(Math.random()*72);st='run';g.classList.remove('off');draw();show();t0=performance.now();clearInterval(tm);tm=setInterval(()=>{const l=5-(performance.now()-t0)/1000;c.textContent='00:0'+Math.max(0,Math.ceil(l));if(l<=0)end('lost')},100)});
ans=-1;draw();show();document.addEventListener('lang',show)}
"""


def page(path, title, desc, body, strings, cls="", js=""):
    """title, desc와 strings의 값은 (한국어, 영어, 베트남어)"""
    canon = SITE + "channels/" + path
    T = {**UI, "title": title, **strings}
    def i(k, tag="span", extra=""): return f'<{tag} data-i="{k}"{extra}>{esc(T[k][0])}</{tag}>'
    body = body(i) if callable(body) else body
    used = {k: v for k, v in T.items() if f'data-i="{k}"' in body or k in ("title", "about", "posts", "contact", "privacy", "terms", "brand", "chs") or k.startswith("q_")}
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title[0])}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0d0c10">
<link rel="icon" href="{FAV}">
<meta property="og:type" content="website"><meta property="og:site_name" content="봄날노트">
<meta property="og:title" content="{esc(title[0])}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}og.png"><meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<style>{CSS}</style>
{ADS}</head>
<body class="{cls}">
<header class="top"><div class="w"><a class="logo" href="../">{LOGO}{i("brand")}</a>
<nav>{i("chs", "a", ' href="./"')}{i("posts", "a", ' class="h" href="../notes/"')}{i("contact", "a", ' class="h" href="../#contact"')}</nav>
<select id="langSel" aria-label="Language / 언어"><option value="ko">한국어</option><option value="en">English</option><option value="vi">Tiếng Việt</option></select></div></header>
<main>
{body}
</main>
<footer><div class="w"><nav>{i("about", "a", ' href="../about.html"')}{i("chs", "a", ' href="./"')}{i("posts", "a", ' href="../notes/"')}{i("contact", "a", ' href="../#contact"')}{i("privacy", "a", ' href="../privacy.html"')}{i("terms", "a", ' href="../terms.html"')}</nav><span>© 2026 봄날노트</span></div></footer>
<script>{JS.replace("__T__", json.dumps(used, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))}{js}</script>
</body>
</html>
"""


def thumb(v): return f"https://i.ytimg.com/vi/{v[0]}/{v[1]}.jpg"

def widget(c, i, s):
    if c["cls"] == "rtp":
        s["w1"] = ("1년 동안 만든 전기 (TWh)", "Electricity made in one year (TWh)", "Sản lượng điện trong một năm (TWh)")
        s["w2"] = ("중국", "China", "Trung Quốc"); s["w3"] = ("미국", "USA", "Mỹ")
        s["w4"] = ("막대 높이는 실제 값에 비례합니다. 자료: Ember·Energy Institute, Our World in Data. 홍콩·마카오·대만 제외.", "Bar heights are to scale. Source: Ember and Energy Institute via Our World in Data. Excludes Hong Kong, Macao and Taiwan.", "Chiều cao cột đúng tỷ lệ. Nguồn: Ember và Energy Institute, qua Our World in Data. Không gồm Hồng Kông, Ma Cao và Đài Loan.")
        s["n1"], s["n2"] = ("10,583", "10,583", "10.583"), ("4,520", "4,520", "4.520"); h = 170
        return f"""<div class="duel">{i("w1", "p", ' style="text-align:center;font-weight:700"')}<b class="y">2025</b>
<div class="b"><div style="--c:#d6323b"><span class="n" style="background:none;color:inherit" data-i="n1">10,583</span><i style="height:{h}px"></i>{i("w2")}</div><div style="--c:#3d5ba6"><span class="n" style="background:none;color:inherit" data-i="n2">4,520</span><i style="height:{round(h * 4520 / 10583)}px"></i>{i("w3")}</div></div>{i("w4", "small")}</div>"""
    if c["cls"] == "ybl":
        s.update({"qh": ("3 사이에 숨은 8을 찾으세요", "Find the 8 hiding among the 3s", "Tìm số 8 giữa những số 3"),
                  "qk": ("직접 해 보기", "Try it now", "Thử ngay"),
                  "q_start": ("시작", "Start", "Bắt đầu"), "q_again": ("다시 하기", "Try again", "Thử lại"),
                  "q_idle": ("시간은 5초입니다.", "You have 5 seconds.", "Bạn có 5 giây."), "q_run": ("찾으면 바로 누르세요.", "Tap it as soon as you see it.", "Nhấn ngay khi bạn thấy."),
                  "q_won": ("{s}초 만에 찾았습니다.", "Found it in {s} seconds.", "Bạn tìm ra sau {s} giây."), "q_lost": ("5초가 지났습니다. 여기 있었습니다.", "Time is up. Here it was.", "Hết giờ. Nó ở đây.")})
        return f"""<div class="quiz"><div class="r">{i("qk")}<span id="qc">00:05</span></div>{i("qh", "p", ' class="q"')}
<div class="gr off" id="gr"></div><div class="f"><p id="qm" aria-live="polite"></p><button class="btn" id="qb" type="button">시작</button></div></div>"""
    s.update({"m0": ("호찌민시에서 어디가 더 가까울까요?", "Which is closer to Ho Chi Minh City?", "Từ TP. Hồ Chí Minh, nơi nào gần hơn?"),
              "n1": ("1,140 km", "1,140 km", "1.140 km"), "n2": ("1,100 km", "1,100 km", "1.100 km"),
              "m1": ("하노이", "Hanoi", "Hà Nội"), "m2": ("싱가포르", "Singapore", "Singapore"),
              "m3": ("도시 중심 사이의 직선거리를 반올림한 값이며, 두 선은 같은 축척입니다.", "Rounded straight-line distances between city centres, both drawn to the same scale.", "Khoảng cách đường thẳng giữa hai trung tâm, đã làm tròn, vẽ cùng tỷ lệ.")})
    return f"""<div class="dist">{i("m0", "h2")}<div class="l" style="--c:#ff7a6b;--v:100%"><p>{i("m1")}<b data-i="n1">1,140 km</b></p><i></i></div>
<div class="l" style="--c:#5cc4ff;--v:{1100 / 1140 * 100:.1f}%"><p>{i("m2")}<b data-i="n2">1,100 km</b></p><i></i></div>{i("m3", "small")}</div>"""


def channel(c):
    s = {"tag": c["tag"], "desc": c["desc"]}
    for n, h in enumerate(c["how"]): s[f"h{n}"] = h
    for n, v in enumerate(c["vids"]): s[f"t{n}"], s[f"d{n}"] = v[2], v[3]
    rest = [x for x in CH if x is not c]
    for n, o in enumerate(rest): s[f"o{n}"] = o["tag"]
    yt = f'https://www.youtube.com/@{c["handle"]}'
    def body(i):
        cards = "".join(f'''<li><a class="th" href="https://www.youtube.com/shorts/{v[0]}" data-src="https://www.youtube-nocookie.com/embed/{v[0]}?autoplay=1&amp;playsinline=1&amp;rel=0" aria-label="{esc(v[2][0])}"><img src="{thumb(v)}" alt="" width="360" height="640" loading="lazy"></a>{i(f"t{n}", "h3")}{i(f"d{n}", "p")}</li>''' for n, v in enumerate(c["vids"]))
        return f"""<section class="hero"><div class="w"><div><p class="crumb"><a href="./" data-i="chs">유튜브 채널</a></p><h1 lang="{'vi' if c['cls'] == 'bdv' else 'en'}">{esc(c['name'])}</h1>{i("tag", "p", ' class="tag"')}{i("desc", "p", ' class="d"')}{i("sub", "a", f' class="btn" href="{yt}?sub_confirmation=1"')}</div>
{WID}</div></section>
<section class="sec"><div class="w">{i("pick", "h2")}{i("pickd", "p", ' class="sd"')}<ul class="vs">{cards}</ul></div></section>
<section class="sec lt"><div class="w"><a class="th" id="latest" href="{yt}/shorts" data-src="https://www.youtube-nocookie.com/embed/videoseries?list=UUSH{c['uc'][2:]}&amp;autoplay=1&amp;playsinline=1&amp;rel=0" aria-label="최신 영상"><span class="nm" lang="{'vi' if c['cls'] == 'bdv' else 'en'}">{esc(c['name'])}</span></a>
<div>{i("latest", "h2")}{i("latestd", "p", ' class="sd"')}<div class="btns"><button class="btn" id="latestBtn" type="button" data-i="latestb">최신 영상 재생</button>{i("sub", "a", f' class="btn alt" href="{yt}?sub_confirmation=1"')}</div>
<div class="how">{i("how", "h3")}<ul>{"".join(i(f"h{n}", "li") for n in range(len(c["how"])))}</ul></div></div></div></section>
<section class="sec ot"><div class="w">{i("others", "h2")}<div class="g">{"".join(f'<a class="{o["cls"]}" href="{o["slug"]}.html"><h3>{esc(o["name"])}</h3>{i(f"o{n}", "p")}</a>' for n, o in enumerate(rest))}</div></div></section>"""
    # 위젯 문구를 먼저 등록한 뒤 본문을 만듭니다.
    WID = widget(c, lambda k, tag="span", extra="": f'<{tag} data-i="{k}"{extra}>{esc(s[k][0])}</{tag}>', s)
    title = tuple(f'{c["name"]}: {t} | {b}' for t, b in zip(c["tag"], UI["brand"]))
    return page(c["slug"] + ".html", title, c["desc"][0], body, s, c["cls"], QUIZ_JS if c["cls"] == "ybl" else "")


def hub():
    s = {"hd": ("나라별 숫자, 뇌를 속이는 문제, 지도로 보는 베트남. 서로 다른 세 채널에서 1분짜리 영상을 만듭니다.",
                "Countries in numbers, tests that fool your brain, and Vietnam on the map. Three different channels, one minute at a time.",
                "Các quốc gia qua con số, những bài thử đánh lừa bộ não và Việt Nam trên bản đồ. Ba kênh khác nhau, mỗi video khoảng một phút.")}
    for n, c in enumerate(CH): s[f"a{n}"], s[f"b{n}"] = c["tag"], c["desc"]
    def body(i):
        rows = "".join(f'''<a class="ch {c["cls"]}" href="{c["slug"]}.html"><div class="w"><div class="t"><h2>{esc(c["name"])}</h2>{i(f"a{n}", "p", ' class="tag"')}{i(f"b{n}", "p", ' class="d"')}{i("enter", "span", ' class="btn"')}</div>
<div class="fan" aria-hidden="true">{"".join(f'<img src="{thumb(c["vids"][k])}" alt="" width="360" height="640" loading="lazy">' for k in (0, 1, 3))}</div></div></a>''' for n, c in enumerate(CH))
        return f"""<section class="hub-h"><div class="w">{i("chs", "h1")}{i("hd", "p", ' class="d"')}</div></section>{rows}"""
    return page("", tuple(f"{a} | {b}" for a, b in zip(UI["chs"], UI["brand"])), s["hd"][0], body, s)


def main():
    out = ROOT / "channels"; out.mkdir(exist_ok=True)
    (out / "index.html").write_text(hub(), encoding="utf-8", newline="\n")
    for c in CH: (out / f"{c['slug']}.html").write_text(channel(c), encoding="utf-8", newline="\n")
    print(f"채널 페이지 {len(CH) + 1}개, 영상 {sum(len(c['vids']) for c in CH)}개")

if __name__ == "__main__":
    main()
