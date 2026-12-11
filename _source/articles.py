# -*- coding: utf-8 -*-
"""Blog articles. Placeholders: {book} {prices} {contact} {faq} {phone} and price keys {under2} {over2} ..."""

DATE = {'a1': '2026-12-10', 'a2': '2026-12-10', 'a3': '2026-12-10'}
IMG = {'a1': 'hero-laundry', 'a2': 'machine-room', 'a3': 'folding'}

A = {}

# ============ A1: laundry with hotel pickup ============
A['a1'] = {
'vi': dict(
 title='Giặt sấy Nha Trang giao nhận tận khách sạn: hướng dẫn cho khách du lịch',
 desc='Đi du lịch Nha Trang và cần giặt đồ? Cách đặt dịch vụ giặt sấy giao nhận tận khách sạn, giá tham khảo và mẹo để nhận đồ đúng giờ.',
 mins=5,
 body='''
<p>Sau vài ngày tắm biển ở Nha Trang, vali thường đầy đồ ẩm, dính cát và mùi kem chống nắng. Giặt trong phòng khách sạn thì lâu khô, còn dịch vụ giặt của khách sạn đôi khi tính theo từng món nên khá tốn kém. Một cách tiện hơn là dùng <strong>dịch vụ giặt sấy giao nhận tận khách sạn</strong>.</p>
<div class="toc"><b>Nội dung</b><ol><li><a href="#vi-1">Giặt sấy giao nhận tận nơi là gì?</a></li><li><a href="#vi-2">Cách đặt dịch vụ ở Blue Laundry</a></li><li><a href="#vi-3">Chi phí tham khảo</a></li><li><a href="#vi-4">Mẹo để nhận đồ đúng giờ</a></li></ol></div>
<h2 id="vi-1">Giặt sấy giao nhận tận nơi là gì?</h2>
<p>Bạn đặt lịch, nhân viên tiệm giặt đến khách sạn, nhà nghỉ hoặc homestay để lấy đồ. Đồ được cân, giặt bằng máy, sấy khô, gấp gọn rồi mang trả lại tận phòng hoặc gửi lễ tân. Bạn không phải mang túi đồ đi tìm tiệm giặt giữa trời nắng.</p>
<h2 id="vi-2">Cách đặt dịch vụ ở Blue Laundry</h2>
<ol>
<li><strong>Chọn dịch vụ</strong> trên trang <a href="{book}">Đặt dịch vụ</a>: giặt sấy, giặt chăn ga, ủi đồ hoặc vệ sinh giày.</li>
<li><strong>Để lại thông tin</strong>: tên, số điện thoại hoặc Zalo, WhatsApp, KakaoTalk, tên khách sạn và số phòng.</li>
<li><strong>Chờ xác nhận</strong>: chúng tôi liên hệ để chốt giờ lấy đồ và báo phí giao nhận.</li>
<li><strong>Nhận đồ sạch</strong> tại phòng hoặc quầy lễ tân.</li>
</ol>
<p>Bạn cũng có thể gọi hotline {phone} hoặc mang đồ thẳng tới tiệm ở 37 Tôn Đản, phường Lộc Thọ (mở cửa 7:00 – 22:00).</p>
<h2 id="vi-3">Chi phí tham khảo</h2>
<table><tr><th>Dịch vụ</th><th>Giá</th></tr>
<tr><td>Giặt sấy dưới 2kg</td><td>{under2} / lần</td></tr>
<tr><td>Giặt sấy từ 2kg</td><td>{over2} / kg</td></tr>
<tr><td>Chăn, ga, gối</td><td>{bedding} / kg</td></tr>
<tr><td>Ủi đồ</td><td>{iron} / cái</td></tr>
<tr><td>Giao nhận tận nơi</td><td>từ {delivery} / lượt</td></tr></table>
<p>Xem đầy đủ ở <a href="{prices}">bảng giá</a>. Một người đi 4–5 ngày thường có khoảng 2–4kg đồ.</p>
<h2 id="vi-4">Mẹo để nhận đồ đúng giờ</h2>
<ul>
<li>Đặt sớm vào buổi sáng nếu bạn cần đồ trong ngày.</li>
<li>Ghi chú giờ trả phòng hoặc giờ ra sân bay để tiệm sắp xếp.</li>
<li>Chọn <em>giặt riêng quần áo trắng</em> nếu có áo trắng, đồ trắng dễ bị lem màu khi giặt chung.</li>
<li>Lấy hết đồ trong túi quần áo trước khi gửi.</li>
</ul>
<div class="box">Sẵn sàng giặt đồ? <a href="{book}">Đặt dịch vụ online</a> chỉ mất chưa tới một phút.</div>
'''),
'en': dict(
 title='Laundry Service in Nha Trang with Hotel Pickup: A Traveler’s Guide',
 desc='Need laundry in Nha Trang? How hotel pickup laundry works, what it costs and tips to get your clothes back on time.',
 mins=5,
 body='''
<p>After a few beach days in Nha Trang, most suitcases are full of damp, sandy clothes that smell of sunscreen. Washing in the hotel sink takes ages to dry, and hotel laundry is often charged per item. The easy option is a <strong>laundry service with hotel pickup and delivery</strong>.</p>
<div class="toc"><b>Contents</b><ol><li><a href="#en-1">How hotel pickup laundry works</a></li><li><a href="#en-2">How to book with Blue Laundry</a></li><li><a href="#en-3">What it costs</a></li><li><a href="#en-4">Tips to get your laundry back on time</a></li></ol></div>
<h2 id="en-1">How hotel pickup laundry works</h2>
<p>You book a time, a staff member comes to your hotel, guesthouse or homestay and collects your bag. Your clothes are weighed, machine washed, tumble dried and folded, then delivered back to your room or the front desk. No walking around in the heat looking for a laundromat.</p>
<h2 id="en-2">How to book with Blue Laundry</h2>
<ol>
<li><strong>Choose services</strong> on the <a href="{book}">booking page</a>: wash & dry, bedding, ironing or shoe cleaning.</li>
<li><strong>Leave your details</strong>: name, phone or WhatsApp, Zalo, KakaoTalk, plus hotel name and room number.</li>
<li><strong>Get confirmation</strong>: we contact you to agree the pickup time and the delivery fee.</li>
<li><strong>Receive clean clothes</strong> in your room or at reception.</li>
</ol>
<p>You can also call {phone} or drop your laundry at our shop, 37 Ton Dan St, Loc Tho Ward (open 7 am – 10 pm).</p>
<h2 id="en-3">What it costs</h2>
<table><tr><th>Service</th><th>Price</th></tr>
<tr><td>Wash & dry under 2 kg</td><td>{under2} / order</td></tr>
<tr><td>Wash & dry from 2 kg</td><td>{over2} / kg</td></tr>
<tr><td>Bedding</td><td>{bedding} / kg</td></tr>
<tr><td>Ironing</td><td>{iron} / item</td></tr>
<tr><td>Pickup & delivery</td><td>from {delivery} / trip</td></tr></table>
<p>See the full <a href="{prices}">price list</a>. One person traveling for 4–5 days usually has about 2–4 kg of laundry.</p>
<h2 id="en-4">Tips to get your laundry back on time</h2>
<ul>
<li>Book in the morning if you need your clothes the same day.</li>
<li>Add your check-out or flight time in the notes so we can plan.</li>
<li>Choose <em>wash whites separately</em> for white shirts – whites can pick up colour in a mixed load.</li>
<li>Empty all pockets before handing over your bag.</li>
</ul>
<div class="box">Ready? <a href="{book}">Book online</a> in less than a minute.</div>
'''),
'ru': dict(
 title='Прачечная в Нячанге с доставкой в отель: гид для туристов',
 desc='Нужно постирать вещи в Нячанге? Как работает прачечная с забором из отеля, сколько стоит и как получить вещи вовремя.',
 mins=5,
 body='''
<p>После нескольких дней на пляже в Нячанге чемодан полон влажной одежды с песком и запахом крема от загара. В номере вещи сохнут долго, а прачечная отеля часто считает каждую вещь отдельно. Удобнее воспользоваться <strong>прачечной с забором и доставкой в отель</strong>.</p>
<div class="toc"><b>Содержание</b><ol><li><a href="#ru-1">Как это работает</a></li><li><a href="#ru-2">Как заказать в Blue Laundry</a></li><li><a href="#ru-3">Сколько стоит</a></li><li><a href="#ru-4">Советы</a></li></ol></div>
<h2 id="ru-1">Как это работает</h2>
<p>Вы выбираете время, сотрудник приезжает в отель или апартаменты и забирает пакет с вещами. Вещи взвешивают, стирают в машине, сушат, складывают и привозят обратно в номер или на ресепшен.</p>
<h2 id="ru-2">Как заказать в Blue Laundry</h2>
<ol>
<li><strong>Выберите услуги</strong> на <a href="{book}">странице заказа</a>: стирка и сушка, постельное бельё, глажка или чистка обуви.</li>
<li><strong>Оставьте данные</strong>: имя, телефон или WhatsApp, Zalo, KakaoTalk, название отеля и номер комнаты.</li>
<li><strong>Дождитесь подтверждения</strong>: мы согласуем время и стоимость доставки.</li>
<li><strong>Получите чистые вещи</strong> в номере или на ресепшене.</li>
</ol>
<p>Также можно позвонить {phone} или принести вещи в прачечную на ул. Тон Дан, 37 (ежедневно 7:00 – 22:00).</p>
<h2 id="ru-3">Сколько стоит</h2>
<table><tr><th>Услуга</th><th>Цена</th></tr>
<tr><td>Стирка и сушка до 2 кг</td><td>{under2} / заказ</td></tr>
<tr><td>Стирка и сушка от 2 кг</td><td>{over2} / кг</td></tr>
<tr><td>Постельное бельё</td><td>{bedding} / кг</td></tr>
<tr><td>Глажка</td><td>{iron} / шт.</td></tr>
<tr><td>Забор и доставка</td><td>от {delivery}</td></tr></table>
<p>Полный <a href="{prices}">прайс-лист</a>. За 4–5 дней у одного человека обычно набирается 2–4 кг вещей.</p>
<h2 id="ru-4">Советы</h2>
<ul>
<li>Заказывайте утром, если вещи нужны в тот же день.</li>
<li>Укажите в примечании время выезда или вылета.</li>
<li>Выберите <em>отдельную стирку белого</em>, если есть белые вещи.</li>
<li>Проверьте карманы перед отправкой.</li>
</ul>
<div class="box"><a href="{book}">Оформить заказ онлайн</a> — меньше минуты.</div>
'''),
'ko': dict(
 title='나트랑 세탁 서비스 호텔 수거·배달 이용 가이드',
 desc='나트랑 여행 중 빨래가 필요하다면? 호텔 수거 세탁 서비스 이용 방법, 요금, 제때 받는 팁을 정리했습니다.',
 mins=4,
 body='''
<p>나트랑에서 며칠 바다를 즐기다 보면 캐리어는 눅눅하고 모래 묻은 옷으로 가득 찹니다. 호텔 방에서 손빨래를 하면 잘 마르지 않고, 호텔 세탁은 옷마다 요금을 받아 부담스러울 수 있습니다. 그럴 때는 <strong>호텔 수거·배달 세탁 서비스</strong>가 편리합니다.</p>
<div class="toc"><b>목차</b><ol><li><a href="#ko-1">이용 방식</a></li><li><a href="#ko-2">Blue Laundry 예약 방법</a></li><li><a href="#ko-3">요금</a></li><li><a href="#ko-4">제때 받는 팁</a></li></ol></div>
<h2 id="ko-1">이용 방식</h2>
<p>시간을 예약하면 직원이 호텔이나 홈스테이로 와서 세탁물을 수거합니다. 무게를 재고 세탁기로 세탁, 건조한 뒤 깔끔하게 개어 객실이나 프런트로 배달합니다.</p>
<h2 id="ko-2">Blue Laundry 예약 방법</h2>
<ol>
<li><a href="{book}">예약 페이지</a>에서 <strong>서비스 선택</strong>: 세탁·건조, 침구, 다림질, 신발 세탁.</li>
<li><strong>정보 입력</strong>: 이름, 전화번호 또는 카카오톡·WhatsApp·Zalo, 호텔명과 객실 번호.</li>
<li><strong>확인 연락</strong>: 수거 시간과 배달비를 안내해 드립니다.</li>
<li>객실이나 프런트에서 <strong>깨끗한 옷 수령</strong>.</li>
</ol>
<p>전화({phone})로 예약하거나 매장(똔단거리 37번지, 매일 07:00–22:00)에 직접 맡겨도 됩니다.</p>
<h2 id="ko-3">요금</h2>
<table><tr><th>서비스</th><th>요금</th></tr>
<tr><td>세탁·건조 2kg 미만</td><td>1회 {under2}</td></tr>
<tr><td>세탁·건조 2kg 이상</td><td>kg당 {over2}</td></tr>
<tr><td>침구</td><td>kg당 {bedding}</td></tr>
<tr><td>다림질</td><td>벌당 {iron}</td></tr>
<tr><td>수거·배달</td><td>{delivery}부터</td></tr></table>
<p>전체 <a href="{prices}">요금표</a>를 확인하세요. 4–5일 여행이면 보통 1인 2–4kg 정도입니다.</p>
<h2 id="ko-4">제때 받는 팁</h2>
<ul>
<li>당일에 필요하면 오전에 예약하세요.</li>
<li>체크아웃·비행 시간을 메모에 적어 주세요.</li>
<li>흰옷이 있다면 <em>흰옷 분리 세탁</em>을 선택하세요.</li>
<li>맡기기 전에 주머니를 꼭 비워 주세요.</li>
</ul>
<div class="box"><a href="{book}">온라인 예약</a>은 1분이면 충분합니다.</div>
'''),
'zh': dict(
 title='芽庄洗衣服务酒店上门取送：游客实用指南',
 desc='在芽庄旅行需要洗衣服？酒店上门取送洗衣服务怎么用、多少钱，以及按时拿回衣物的小技巧。',
 mins=4,
 body='''
<p>在芽庄玩了几天海，行李箱里往往满是潮湿、带沙、有防晒霜味的衣服。在酒店房间手洗不容易干，酒店洗衣又常按件收费。更方便的选择是<strong>酒店上门取送的洗衣服务</strong>。</p>
<div class="toc"><b>目录</b><ol><li><a href="#zh-1">服务方式</a></li><li><a href="#zh-2">如何在 Blue Laundry 预约</a></li><li><a href="#zh-3">费用参考</a></li><li><a href="#zh-4">按时取回的小技巧</a></li></ol></div>
<h2 id="zh-1">服务方式</h2>
<p>预约好时间后，工作人员到酒店或民宿取衣。衣物称重后机洗、烘干、叠好，再送回您的房间或前台。</p>
<h2 id="zh-2">如何在 Blue Laundry 预约</h2>
<ol>
<li>在<a href="{book}">预约页面</a><strong>选择服务</strong>：洗涤烘干、床品、熨烫或洗鞋。</li>
<li><strong>填写信息</strong>：姓名、电话或 WhatsApp、Zalo、KakaoTalk，酒店名称和房号。</li>
<li><strong>等待确认</strong>：我们会联系您确认取衣时间和取送费。</li>
<li>在房间或前台<strong>收取干净衣物</strong>。</li>
</ol>
<p>也可以拨打 {phone}，或直接送到门店（Ton Dan 街 37 号，每天 7:00–22:00）。</p>
<h2 id="zh-3">费用参考</h2>
<table><tr><th>服务</th><th>价格</th></tr>
<tr><td>洗涤烘干 2 公斤以内</td><td>每次 {under2}</td></tr>
<tr><td>洗涤烘干 2 公斤以上</td><td>每公斤 {over2}</td></tr>
<tr><td>床品</td><td>每公斤 {bedding}</td></tr>
<tr><td>熨烫</td><td>每件 {iron}</td></tr>
<tr><td>上门取送</td><td>{delivery} 起</td></tr></table>
<p>完整价格请看<a href="{prices}">价目表</a>。一个人旅行 4–5 天，通常有 2–4 公斤衣物。</p>
<h2 id="zh-4">按时取回的小技巧</h2>
<ul>
<li>如需当天取回，请上午预约。</li>
<li>在备注中写明退房或航班时间。</li>
<li>有白色衣服时选择<em>白色衣物单独洗</em>。</li>
<li>送洗前清空所有口袋。</li>
</ul>
<div class="box"><a href="{book}">在线预约</a>不到一分钟。</div>
'''),
'ja': dict(
 title='ニャチャンのランドリー｜ホテル集荷・お届けサービスの使い方',
 desc='ニャチャン旅行中に洗濯したいときは？ホテル集荷ランドリーの使い方、料金の目安、時間どおりに受け取るコツをまとめました。',
 mins=4,
 body='''
<p>ニャチャンで数日ビーチを楽しむと、スーツケースは湿って砂のついた服でいっぱいになります。部屋で手洗いしてもなかなか乾かず、ホテルのランドリーは1枚ごとの料金で割高なことも。そこで便利なのが<strong>ホテルまで集荷・お届けしてくれるランドリー</strong>です。</p>
<div class="toc"><b>目次</b><ol><li><a href="#ja-1">サービスのしくみ</a></li><li><a href="#ja-2">Blue Laundry の予約方法</a></li><li><a href="#ja-3">料金の目安</a></li><li><a href="#ja-4">時間どおりに受け取るコツ</a></li></ol></div>
<h2 id="ja-1">サービスのしくみ</h2>
<p>時間を予約すると、スタッフがホテルやゲストハウスへ洗濯物を受け取りに伺います。重さを量って洗濯・乾燥し、たたんでお部屋かフロントへお届けします。</p>
<h2 id="ja-2">Blue Laundry の予約方法</h2>
<ol>
<li><a href="{book}">予約ページ</a>で<strong>サービスを選ぶ</strong>：洗濯・乾燥、布団・シーツ、アイロン、靴クリーニング。</li>
<li><strong>情報を入力</strong>：お名前、電話番号または WhatsApp・Zalo・KakaoTalk、ホテル名と部屋番号。</li>
<li><strong>確認の連絡</strong>：集荷時間と配達料をお知らせします。</li>
<li>お部屋かフロントで<strong>きれいな服を受け取る</strong>。</li>
</ol>
<p>お電話（{phone}）や、店舗（トンダン通り37番地、毎日 7:00–22:00）への持ち込みも可能です。</p>
<h2 id="ja-3">料金の目安</h2>
<table><tr><th>サービス</th><th>料金</th></tr>
<tr><td>洗濯・乾燥 2kg未満</td><td>1回 {under2}</td></tr>
<tr><td>洗濯・乾燥 2kg以上</td><td>1kg {over2}</td></tr>
<tr><td>布団・シーツ</td><td>1kg {bedding}</td></tr>
<tr><td>アイロン</td><td>1枚 {iron}</td></tr>
<tr><td>集荷・お届け</td><td>{delivery} から</td></tr></table>
<p>詳しくは<a href="{prices}">料金表</a>へ。4〜5日の旅行なら、1人あたり2〜4kgほどが目安です。</p>
<h2 id="ja-4">時間どおりに受け取るコツ</h2>
<ul>
<li>当日中に必要なら午前中に予約しましょう。</li>
<li>チェックアウトやフライトの時間をメモに書いてください。</li>
<li>白い服があれば<em>白い衣類の分け洗い</em>を選びましょう。</li>
<li>お預けの前にポケットを空にしてください。</li>
</ul>
<div class="box"><a href="{book}">オンライン予約</a>は1分以内で完了します。</div>
'''),
}

# ============ A2: prices explained ============
A['a2'] = {
'vi': dict(
 title='Giặt sấy ở Nha Trang bao nhiêu tiền? Cách tính giá theo kg',
 desc='Giặt sấy theo kg ở Nha Trang tính thế nào? Giải thích bảng giá Blue Laundry, ví dụ tính tiền cho 1 người và cho cả gia đình.',
 mins=4,
 body='''
<p>Câu hỏi khách du lịch hỏi chúng tôi nhiều nhất là: “Giặt hết chỗ đồ này bao nhiêu tiền?”. Bài viết này giải thích cách Blue Laundry tính giá để bạn tự ước lượng trước khi đặt.</p>
<h2>Giặt theo kg hay theo món?</h2>
<p>Quần áo thường ngày (áo thun, quần short, đồ bơi, đồ lót, khăn) được <strong>tính theo cân</strong>. Các dịch vụ cần làm riêng từng món như ủi đồ hay vệ sinh giày được <strong>tính theo cái, theo đôi</strong>.</p>
<h2>Bảng giá Blue Laundry</h2>
<table><tr><th>Dịch vụ</th><th>Cách tính</th><th>Giá</th></tr>
<tr><td>Giặt sấy dưới 2kg</td><td>trọn gói mỗi lần</td><td>{under2}</td></tr>
<tr><td>Giặt sấy từ 2kg</td><td>theo kg</td><td>{over2}</td></tr>
<tr><td>Chăn, ga, gối</td><td>theo kg</td><td>{bedding}</td></tr>
<tr><td>Ủi đồ</td><td>theo cái</td><td>{iron}</td></tr>
<tr><td>Vệ sinh giày</td><td>theo đôi</td><td>{shoes}</td></tr>
<tr><td>Giặt riêng đồ trắng</td><td>phụ thu mỗi lần</td><td>{whites}</td></tr>
<tr><td>Giao nhận tận nơi</td><td>mỗi lượt, theo khoảng cách</td><td>từ {delivery}</td></tr></table>
<h2>Ví dụ tính tiền</h2>
<p><strong>Một người đi 3 ngày</strong>, khoảng 1,5kg đồ: tính trọn gói {under2}.</p>
<p><strong>Cặp đôi đi 5 ngày</strong>, khoảng 4kg đồ: 4 × {over2} = {ex4kg}. Nếu thêm giặt riêng đồ trắng thì cộng {whites}.</p>
<p>Nếu cần giao nhận tận khách sạn, cộng thêm phí giao nhận (từ {delivery}). Nhân viên sẽ báo phí chính xác khi xác nhận đơn.</p>
<h2>Cách tiết kiệm</h2>
<ul>
<li>Gom đồ giặt một lần thay vì nhiều lần nhỏ.</li>
<li>Mang đồ tới tiệm ở 37 Tôn Đản nếu bạn ở gần để không mất phí giao nhận.</li>
<li>Chỉ ủi những món thật sự cần, như sơ mi đi tiệc tối.</li>
</ul>
<div class="box">Xem <a href="{prices}">bảng giá đầy đủ</a> hoặc <a href="{book}">đặt dịch vụ ngay</a>: form sẽ tự tính tổng tiền cho bạn.</div>
'''),
'en': dict(
 title='How Much Does Laundry Cost in Nha Trang? Prices per kg Explained',
 desc='How per-kg laundry pricing works in Nha Trang, with Blue Laundry’s price list and worked examples for solo travelers and couples.',
 mins=4,
 body='''
<p>The question travelers ask us most is: “How much to wash all of this?” Here is how Blue Laundry prices work, so you can estimate before you book.</p>
<h2>Per kg or per item?</h2>
<p>Everyday clothes – T-shirts, shorts, swimwear, underwear, towels – are <strong>priced by weight</strong>. Services done item by item, like ironing and shoe cleaning, are <strong>priced per item or per pair</strong>.</p>
<h2>Blue Laundry price list</h2>
<table><tr><th>Service</th><th>Charged</th><th>Price</th></tr>
<tr><td>Wash & dry under 2 kg</td><td>flat, per order</td><td>{under2}</td></tr>
<tr><td>Wash & dry from 2 kg</td><td>per kg</td><td>{over2}</td></tr>
<tr><td>Bedding</td><td>per kg</td><td>{bedding}</td></tr>
<tr><td>Ironing</td><td>per item</td><td>{iron}</td></tr>
<tr><td>Shoe cleaning</td><td>per pair</td><td>{shoes}</td></tr>
<tr><td>Wash whites separately</td><td>extra, per order</td><td>{whites}</td></tr>
<tr><td>Pickup & delivery</td><td>per trip, by distance</td><td>from {delivery}</td></tr></table>
<h2>Worked examples</h2>
<p><strong>Solo traveler, 3 days</strong>, about 1.5 kg: flat {under2}.</p>
<p><strong>Couple, 5 days</strong>, about 4 kg: 4 × {over2} = {ex4kg}. Add {whites} if you want whites washed separately.</p>
<p>For hotel pickup and delivery, add the delivery fee (from {delivery}). We confirm the exact amount with your order.</p>
<h2>Ways to save</h2>
<ul>
<li>Send everything in one go rather than several small loads.</li>
<li>If you stay nearby, drop your laundry at 37 Ton Dan St – no delivery fee.</li>
<li>Only iron what you really need, like a shirt for dinner.</li>
</ul>
<div class="box">See the <a href="{prices}">full price list</a> or <a href="{book}">book now</a> – the form adds up the total for you.</div>
'''),
'ru': dict(
 title='Сколько стоит стирка в Нячанге? Цены за кг',
 desc='Как считается стоимость стирки за кг в Нячанге: прайс Blue Laundry и примеры расчёта для одного туриста и пары.',
 mins=4,
 body='''
<p>Чаще всего туристы спрашивают нас: «Сколько стоит постирать всё это?» Рассказываем, как считается цена в Blue Laundry, чтобы вы могли прикинуть заранее.</p>
<h2>За кг или за вещь?</h2>
<p>Обычная одежда — футболки, шорты, купальники, бельё, полотенца — <strong>оплачивается по весу</strong>. Глажка и чистка обуви считаются <strong>поштучно</strong>.</p>
<h2>Прайс Blue Laundry</h2>
<table><tr><th>Услуга</th><th>Расчёт</th><th>Цена</th></tr>
<tr><td>Стирка и сушка до 2 кг</td><td>фиксированно за заказ</td><td>{under2}</td></tr>
<tr><td>Стирка и сушка от 2 кг</td><td>за кг</td><td>{over2}</td></tr>
<tr><td>Постельное бельё</td><td>за кг</td><td>{bedding}</td></tr>
<tr><td>Глажка</td><td>за вещь</td><td>{iron}</td></tr>
<tr><td>Чистка обуви</td><td>за пару</td><td>{shoes}</td></tr>
<tr><td>Отдельная стирка белого</td><td>доплата за заказ</td><td>{whites}</td></tr>
<tr><td>Забор и доставка</td><td>за поездку</td><td>от {delivery}</td></tr></table>
<h2>Примеры</h2>
<p><strong>Один человек, 3 дня</strong>, около 1,5 кг: {under2}.</p>
<p><strong>Пара, 5 дней</strong>, около 4 кг: 4 × {over2} = {ex4kg}. Плюс {whites}, если белое нужно стирать отдельно.</p>
<p>Если нужна доставка в отель, добавьте стоимость поездки (от {delivery}).</p>
<h2>Как сэкономить</h2>
<ul>
<li>Отдавайте вещи одной партией, а не несколькими маленькими.</li>
<li>Если живёте рядом, приносите вещи на ул. Тон Дан, 37 — без платы за доставку.</li>
<li>Гладьте только то, что действительно нужно.</li>
</ul>
<div class="box"><a href="{prices}">Полный прайс</a> или <a href="{book}">заказ онлайн</a> — форма сама посчитает сумму.</div>
'''),
'ko': dict(
 title='나트랑 세탁 요금은 얼마? kg당 요금 계산법',
 desc='나트랑 세탁 kg당 요금은 어떻게 계산될까요? Blue Laundry 요금표와 1인·커플 예시로 쉽게 설명합니다.',
 mins=3,
 body='''
<p>여행자분들이 가장 많이 묻는 질문은 "이거 다 빨면 얼마예요?"입니다. 예약 전에 미리 계산해 보실 수 있도록 Blue Laundry의 요금 방식을 설명합니다.</p>
<h2>kg당 요금? 개당 요금?</h2>
<p>티셔츠, 반바지, 수영복, 속옷, 수건 같은 일상복은 <strong>무게로</strong> 계산합니다. 다림질과 신발 세탁은 <strong>벌·켤레 단위</strong>로 계산합니다.</p>
<h2>Blue Laundry 요금표</h2>
<table><tr><th>서비스</th><th>기준</th><th>요금</th></tr>
<tr><td>세탁·건조 2kg 미만</td><td>1회 정액</td><td>{under2}</td></tr>
<tr><td>세탁·건조 2kg 이상</td><td>kg당</td><td>{over2}</td></tr>
<tr><td>침구</td><td>kg당</td><td>{bedding}</td></tr>
<tr><td>다림질</td><td>벌당</td><td>{iron}</td></tr>
<tr><td>신발 세탁</td><td>켤레당</td><td>{shoes}</td></tr>
<tr><td>흰옷 분리 세탁</td><td>1회 추가</td><td>{whites}</td></tr>
<tr><td>수거·배달</td><td>회당, 거리별</td><td>{delivery}부터</td></tr></table>
<h2>계산 예시</h2>
<p><strong>혼자 3일 여행</strong>, 약 1.5kg: {under2}.</p>
<p><strong>커플 5일 여행</strong>, 약 4kg: 4 × {over2} = {ex4kg}. 흰옷 분리 세탁 시 {whites} 추가.</p>
<p>호텔 수거·배달을 원하시면 배달비({delivery}부터)가 추가됩니다.</p>
<h2>절약 팁</h2>
<ul>
<li>여러 번 나누지 말고 한 번에 모아서 맡기세요.</li>
<li>가까이 묵으신다면 똔단거리 37번지 매장에 직접 맡기면 배달비가 없습니다.</li>
<li>꼭 필요한 옷만 다림질하세요.</li>
</ul>
<div class="box"><a href="{prices}">전체 요금표</a>를 보거나 <a href="{book}">바로 예약</a>하세요. 예약 양식이 합계를 자동으로 계산해 줍니다.</div>
'''),
'zh': dict(
 title='芽庄洗衣多少钱？按公斤计价说明',
 desc='芽庄洗衣按公斤怎么算？Blue Laundry 价目表说明，并附一人和两人旅行的计算示例。',
 mins=3,
 body='''
<p>游客最常问我们的问题是：“这些全部洗要多少钱？”下面说明 Blue Laundry 的计价方式，方便您预约前先估算。</p>
<h2>按公斤还是按件？</h2>
<p>T 恤、短裤、泳衣、内衣、毛巾等日常衣物<strong>按重量计价</strong>；熨烫和洗鞋<strong>按件、按双计价</strong>。</p>
<h2>Blue Laundry 价目表</h2>
<table><tr><th>服务</th><th>计价方式</th><th>价格</th></tr>
<tr><td>洗涤烘干 2 公斤以内</td><td>每次一口价</td><td>{under2}</td></tr>
<tr><td>洗涤烘干 2 公斤以上</td><td>每公斤</td><td>{over2}</td></tr>
<tr><td>床品</td><td>每公斤</td><td>{bedding}</td></tr>
<tr><td>熨烫</td><td>每件</td><td>{iron}</td></tr>
<tr><td>洗鞋</td><td>每双</td><td>{shoes}</td></tr>
<tr><td>白色衣物单独洗</td><td>每次加收</td><td>{whites}</td></tr>
<tr><td>上门取送</td><td>每趟，视距离</td><td>{delivery} 起</td></tr></table>
<h2>计算示例</h2>
<p><strong>一人旅行 3 天</strong>，约 1.5 公斤：{under2}。</p>
<p><strong>两人旅行 5 天</strong>，约 4 公斤：4 × {over2} = {ex4kg}。如需白色衣物单独洗，加 {whites}。</p>
<p>需要酒店上门取送时，另加取送费（{delivery} 起）。</p>
<h2>省钱小技巧</h2>
<ul>
<li>集中一次送洗，比分多次更划算。</li>
<li>住得近的话，可直接送到 Ton Dan 街 37 号门店，免取送费。</li>
<li>只熨真正需要的衣服。</li>
</ul>
<div class="box">查看<a href="{prices}">完整价目表</a>或<a href="{book}">立即预约</a>，表单会自动计算总价。</div>
'''),
'ja': dict(
 title='ニャチャンのランドリー料金はいくら？kg単位の計算方法',
 desc='ニャチャンのランドリーのkg料金はどう計算する？Blue Laundry の料金表と、ひとり旅・カップルの計算例を紹介します。',
 mins=3,
 body='''
<p>旅行者の方からいちばん多い質問は「これ全部でいくらですか？」です。予約前に目安がわかるよう、Blue Laundry の料金のしくみをご説明します。</p>
<h2>kg単位？点数単位？</h2>
<p>Tシャツ、ショートパンツ、水着、下着、タオルなどの普段着は<strong>重さで計算</strong>します。アイロンや靴クリーニングは<strong>1枚・1足ごと</strong>の料金です。</p>
<h2>Blue Laundry 料金表</h2>
<table><tr><th>サービス</th><th>計算方法</th><th>料金</th></tr>
<tr><td>洗濯・乾燥 2kg未満</td><td>1回定額</td><td>{under2}</td></tr>
<tr><td>洗濯・乾燥 2kg以上</td><td>1kgあたり</td><td>{over2}</td></tr>
<tr><td>布団・シーツ</td><td>1kgあたり</td><td>{bedding}</td></tr>
<tr><td>アイロン</td><td>1枚</td><td>{iron}</td></tr>
<tr><td>靴クリーニング</td><td>1足</td><td>{shoes}</td></tr>
<tr><td>白い衣類の分け洗い</td><td>1回追加</td><td>{whites}</td></tr>
<tr><td>集荷・お届け</td><td>1回、距離による</td><td>{delivery} から</td></tr></table>
<h2>計算例</h2>
<p><strong>ひとり旅 3日間</strong>、約1.5kg：{under2}。</p>
<p><strong>カップル 5日間</strong>、約4kg：4 × {over2} = {ex4kg}。白物の分け洗いを付けるなら {whites} 追加。</p>
<p>ホテル集荷・お届けをご希望の場合は配達料（{delivery} から）が加わります。</p>
<h2>節約のコツ</h2>
<ul>
<li>何回かに分けず、まとめて出しましょう。</li>
<li>近くに泊まっているならトンダン通り37番地の店舗へ持ち込めば配達料不要。</li>
<li>アイロンは本当に必要な服だけに。</li>
</ul>
<div class="box"><a href="{prices}">料金表</a>を見る、または<a href="{book}">今すぐ予約</a>。フォームが合計金額を自動計算します。</div>
'''),
}

# ============ A3: beach clothes care tips ============
A['a3'] = {
'vi': dict(
 title='7 mẹo giữ quần áo sạch thơm khi đi biển Nha Trang',
 desc='Cát, nước biển, kem chống nắng làm quần áo nhanh bẩn và có mùi. 7 mẹo đơn giản để giữ quần áo sạch thơm suốt chuyến đi Nha Trang.',
 mins=4,
 body='''
<p>Nắng, gió và nước biển là thứ làm nên Nha Trang, nhưng cũng làm quần áo nhanh bẩn: cát bám vào đường may, muối làm vải cứng, kem chống nắng để lại vết ố vàng. Dưới đây là vài mẹo nhỏ chúng tôi hay chia sẻ với khách.</p>
<h2>1. Giũ cát ngay khi rời bãi biển</h2>
<p>Lộn trái túi quần, giũ mạnh khăn và đồ bơi trước khi bỏ vào túi. Cát mang về phòng càng ít thì đồ giặt càng sạch.</p>
<h2>2. Xả đồ bơi bằng nước ngọt</h2>
<p>Nước muối và clo trong hồ bơi làm vải co giãn nhanh hỏng. Xả đồ bơi bằng nước sạch ngay khi về, không vắt xoắn mà ép nhẹ trong khăn.</p>
<h2>3. Đừng để đồ ẩm trong vali</h2>
<p>Khí hậu Nha Trang nóng ẩm, đồ ẩm để trong túi kín chỉ một ngày đã có mùi. Treo hoặc trải đồ ra cho thoáng trước khi gửi giặt.</p>
<h2>4. Cẩn thận với kem chống nắng</h2>
<p>Một số loại kem chống nắng để lại vết vàng trên áo trắng. Thoa kem và chờ khô trước khi mặc áo, và báo cho tiệm giặt biết nếu có vết ố.</p>
<h2>5. Tách đồ trắng và đồ màu</h2>
<p>Đồ bơi, khăn biển thường có màu đậm và dễ phai. Khi gửi giặt, hãy chọn <em>giặt riêng quần áo trắng</em> để áo trắng không bị lem màu.</p>
<h2>6. Mang ít đồ, giặt giữa chuyến</h2>
<p>Thay vì mang đủ đồ cho cả chuyến, bạn mang một nửa và giặt giữa chuyến. Vali nhẹ hơn, đỡ tốn phí hành lý máy bay.</p>
<h2>7. Vệ sinh giày dính cát</h2>
<p>Giày thể thao đi biển hay bị cát và mùi. Gõ bỏ cát, phơi khô, hoặc gửi <a href="{prices}">vệ sinh giày</a> trước ngày về.</p>
<div class="box">Không có thời gian giặt? Blue Laundry đến tận khách sạn lấy đồ. <a href="{book}">Đặt dịch vụ</a> hoặc gọi {phone}.</div>
'''),
'en': dict(
 title='7 Tips to Keep Your Clothes Fresh on a Nha Trang Beach Holiday',
 desc='Sand, salt water and sunscreen make clothes dirty and smelly fast. Seven simple tips to keep your clothes fresh during your Nha Trang trip.',
 mins=4,
 body='''
<p>Sun, wind and sea are what make Nha Trang great, but they are hard on clothes: sand gets into seams, salt stiffens fabric and sunscreen leaves yellow marks. Here are some tips we often share with our customers.</p>
<h2>1. Shake off sand before you leave the beach</h2>
<p>Turn pockets inside out and shake towels and swimwear well. The less sand you bring back, the cleaner your laundry.</p>
<h2>2. Rinse swimwear in fresh water</h2>
<p>Salt and pool chlorine wear out stretchy fabric. Rinse swimwear in clean water as soon as you get back, and press it in a towel instead of wringing.</p>
<h2>3. Never leave damp clothes in your suitcase</h2>
<p>Nha Trang is hot and humid; damp clothes in a closed bag start to smell within a day. Hang them up or spread them out before sending them for laundry.</p>
<h2>4. Watch out for sunscreen stains</h2>
<p>Some sunscreens leave yellow stains on white tops. Let sunscreen dry before dressing, and tell the laundry about any stains.</p>
<h2>5. Separate whites from colours</h2>
<p>Swimwear and beach towels are often bright and can bleed colour. When you book, choose <em>wash whites separately</em> to keep white tops white.</p>
<h2>6. Pack less, wash mid-trip</h2>
<p>Pack half the clothes and do one laundry mid-trip. Your suitcase is lighter and you may avoid extra baggage fees.</p>
<h2>7. Clean sandy shoes</h2>
<p>Sneakers worn to the beach collect sand and odour. Knock out the sand, let them dry, or send them for <a href="{prices}">shoe cleaning</a> before you fly home.</p>
<div class="box">No time to wash? Blue Laundry picks up from your hotel. <a href="{book}">Book online</a> or call {phone}.</div>
'''),
'ru': dict(
 title='7 советов: как сохранить одежду свежей на море в Нячанге',
 desc='Песок, солёная вода и крем от загара быстро портят одежду. Семь простых советов, как сохранить вещи чистыми во время отдыха в Нячанге.',
 mins=4,
 body='''
<p>Солнце, ветер и море — это и есть Нячанг, но одежде от них непросто: песок забивается в швы, соль делает ткань жёсткой, а крем от загара оставляет жёлтые пятна. Вот советы, которыми мы часто делимся с клиентами.</p>
<h2>1. Стряхивайте песок ещё на пляже</h2>
<p>Выверните карманы, хорошо встряхните полотенца и купальники. Чем меньше песка принесёте, тем чище будут вещи.</p>
<h2>2. Полощите купальники в пресной воде</h2>
<p>Соль и хлор портят эластичную ткань. Сразу промойте купальник чистой водой и не выкручивайте — промокните полотенцем.</p>
<h2>3. Не оставляйте влажные вещи в чемодане</h2>
<p>В жарком влажном климате мокрые вещи в закрытой сумке начинают пахнуть уже через день. Развесьте их перед стиркой.</p>
<h2>4. Осторожно с кремом от загара</h2>
<p>Некоторые кремы оставляют жёлтые пятна на белом. Дайте крему впитаться перед тем, как одеться, и скажите в прачечной о пятнах.</p>
<h2>5. Отделяйте белое от цветного</h2>
<p>Купальники и пляжные полотенца часто яркие и линяют. При заказе выберите <em>отдельную стирку белого</em>.</p>
<h2>6. Берите меньше вещей</h2>
<p>Возьмите половину одежды и постирайте в середине поездки — чемодан легче, меньше риск доплаты за багаж.</p>
<h2>7. Почистите обувь от песка</h2>
<p>Кроссовки после пляжа полны песка и пахнут. Вытряхните песок, просушите или закажите <a href="{prices}">чистку обуви</a> перед вылетом.</p>
<div class="box">Нет времени на стирку? Blue Laundry заберёт вещи из отеля. <a href="{book}">Заказать онлайн</a> или позвонить {phone}.</div>
'''),
'ko': dict(
 title='나트랑 바다 여행, 옷을 깨끗하게 지키는 7가지 팁',
 desc='모래, 바닷물, 선크림 때문에 옷이 금방 더러워지고 냄새가 납니다. 나트랑 여행 내내 옷을 상쾌하게 지키는 7가지 방법.',
 mins=3,
 body='''
<p>햇살, 바람, 바다가 나트랑의 매력이지만 옷에게는 가혹합니다. 모래는 솔기에 끼고, 소금기는 옷감을 뻣뻣하게 만들고, 선크림은 누런 얼룩을 남깁니다. 고객분들께 자주 알려 드리는 팁을 정리했습니다.</p>
<h2>1. 해변을 떠나기 전에 모래 털기</h2>
<p>주머니를 뒤집고 수건과 수영복을 잘 털어 주세요. 가져오는 모래가 적을수록 세탁 결과가 좋아집니다.</p>
<h2>2. 수영복은 민물로 헹구기</h2>
<p>소금과 수영장 염소는 신축성 원단을 상하게 합니다. 돌아오자마자 깨끗한 물로 헹구고, 비틀어 짜지 말고 수건으로 눌러 물기를 빼세요.</p>
<h2>3. 젖은 옷을 캐리어에 두지 않기</h2>
<p>덥고 습한 나트랑에서는 젖은 옷을 닫힌 가방에 하루만 두어도 냄새가 납니다. 세탁 전에 널어 두세요.</p>
<h2>4. 선크림 얼룩 주의</h2>
<p>일부 선크림은 흰옷에 누런 얼룩을 남깁니다. 선크림이 마른 뒤 옷을 입고, 얼룩이 있으면 세탁소에 알려 주세요.</p>
<h2>5. 흰옷과 색깔 옷 분리</h2>
<p>수영복과 비치타월은 색이 진하고 물이 빠지기 쉽습니다. 예약할 때 <em>흰옷 분리 세탁</em>을 선택하세요.</p>
<h2>6. 짐은 가볍게, 중간에 세탁</h2>
<p>옷을 절반만 챙기고 여행 중간에 한 번 세탁하면 캐리어가 가벼워집니다.</p>
<h2>7. 모래 묻은 신발 세탁</h2>
<p>해변에 신고 간 운동화는 모래와 냄새가 배기 쉽습니다. 모래를 털어 말리거나 귀국 전에 <a href="{prices}">신발 세탁</a>을 맡기세요.</p>
<div class="box">세탁할 시간이 없나요? Blue Laundry가 호텔로 수거하러 갑니다. <a href="{book}">온라인 예약</a> 또는 전화 {phone}.</div>
'''),
'zh': dict(
 title='芽庄海边度假，让衣服保持清爽的 7 个技巧',
 desc='沙子、海水和防晒霜会让衣服很快变脏、有异味。7 个简单技巧，让您在芽庄旅行期间衣物始终干净清爽。',
 mins=3,
 body='''
<p>阳光、海风和大海是芽庄的魅力，但对衣服却不太友好：沙子钻进缝线，盐分让面料发硬，防晒霜留下黄渍。下面是我们常和客人分享的小技巧。</p>
<h2>1. 离开海滩前抖掉沙子</h2>
<p>把口袋翻出来，用力抖一抖毛巾和泳衣。带回的沙子越少，衣服洗得越干净。</p>
<h2>2. 用清水冲洗泳衣</h2>
<p>海水和泳池氯会损伤弹力面料。回来后立即用清水冲洗，不要拧，用毛巾按压吸干。</p>
<h2>3. 不要把湿衣服放在行李箱里</h2>
<p>芽庄天气湿热，湿衣服放在密闭的袋子里一天就会有异味。送洗前先晾开。</p>
<h2>4. 小心防晒霜污渍</h2>
<p>有些防晒霜会在白衣服上留下黄渍。等防晒霜干了再穿衣服，有污渍请告诉洗衣店。</p>
<h2>5. 白色和彩色衣物分开</h2>
<p>泳衣和沙滩巾颜色鲜艳，容易掉色。预约时选择<em>白色衣物单独洗</em>。</p>
<h2>6. 少带衣服，中途洗一次</h2>
<p>只带一半衣服，旅途中洗一次，行李箱更轻，也可能省下超重行李费。</p>
<h2>7. 清洁沾沙的鞋子</h2>
<p>穿去海边的运动鞋容易积沙、有异味。倒掉沙子晾干，或在回国前送去<a href="{prices}">洗鞋</a>。</p>
<div class="box">没时间洗衣服？Blue Laundry 到酒店上门取衣。<a href="{book}">在线预约</a>或拨打 {phone}。</div>
'''),
'ja': dict(
 title='ニャチャンのビーチ旅行で服を清潔に保つ7つのコツ',
 desc='砂・海水・日焼け止めで服はすぐに汚れてにおいます。ニャチャン旅行中、服をさっぱり保つための7つの簡単なコツ。',
 mins=3,
 body='''
<p>太陽と風と海がニャチャンの魅力ですが、服にとっては過酷です。砂は縫い目に入り込み、塩分で生地は硬くなり、日焼け止めは黄ばみの原因に。お客様によくお伝えしているコツをご紹介します。</p>
<h2>1. ビーチを出る前に砂を払う</h2>
<p>ポケットを裏返し、タオルや水着をしっかり振って砂を落としましょう。持ち帰る砂が少ないほど仕上がりがきれいです。</p>
<h2>2. 水着は真水ですすぐ</h2>
<p>塩分やプールの塩素は伸縮素材を傷めます。帰ったらすぐ真水ですすぎ、絞らずにタオルで押さえて水気を取りましょう。</p>
<h2>3. 濡れた服をスーツケースに入れっぱなしにしない</h2>
<p>高温多湿のニャチャンでは、濡れた服を閉じたバッグに入れておくと1日でにおいます。洗濯に出す前に広げて乾かしましょう。</p>
<h2>4. 日焼け止めのシミに注意</h2>
<p>日焼け止めによっては白い服に黄色いシミが残ります。塗ったら乾いてから服を着て、シミがあればランドリーに伝えてください。</p>
<h2>5. 白物と色物を分ける</h2>
<p>水着やビーチタオルは色が濃く、色落ちしやすいもの。予約時に<em>白い衣類の分け洗い</em>を選びましょう。</p>
<h2>6. 荷物は少なめ、旅の途中で洗濯</h2>
<p>服は半分だけ持って行き、旅の途中で一度洗濯すればスーツケースが軽くなります。</p>
<h2>7. 砂だらけの靴もきれいに</h2>
<p>ビーチで履いたスニーカーは砂とにおいがたまりがち。砂を出して乾かすか、帰国前に<a href="{prices}">靴クリーニング</a>へ。</p>
<div class="box">洗濯する時間がない？Blue Laundry がホテルまで集荷に伺います。<a href="{book}">オンライン予約</a>またはお電話 {phone} へ。</div>
'''),
}

# ============ resort areas around Nha Trang (added 10/12/2026) ============
RESORT_H = {'vi': 'Giao nhận tại các khu resort quanh Nha Trang', 'en': 'Pickup at resorts around Nha Trang',
            'ru': 'Забор вещей из курортных отелей вокруг Нячанга', 'ko': '나트랑 주변 리조트 수거·배달',
            'zh': '芽庄周边度假村上门取送', 'ja': 'ニャチャン周辺のリゾートへの集荷・お届け'}
RESORT_P = {
 'vi': 'Không chỉ trong trung tâm, Blue Laundry còn nhận và giao đồ tại các resort quanh thành phố Nha Trang, ví dụ Amiana, Alibu và nhiều resort khác gần thành phố. Bạn chỉ cần nhắn tên resort và số phòng, chúng tôi sẽ báo phí giao nhận theo khoảng cách và hẹn giờ lấy đồ. Bạn có thể gửi và nhận đồ ngay tại quầy lễ tân resort.',
 'en': 'We do not only serve the city centre. Blue Laundry also collects and returns laundry at resorts around Nha Trang city, such as Amiana, Alibu and many other resorts close to town. Send us your resort name and room number; we will quote the delivery fee by distance and agree a pickup time. You can hand over and collect your laundry at the resort reception.',
 'ru': 'Мы работаем не только в центре. Blue Laundry забирает и привозит вещи и в курортные отели вокруг Нячанга, например Amiana, Alibu и многие другие отели рядом с городом. Напишите название отеля и номер комнаты — мы назовём стоимость доставки по расстоянию и согласуем время. Вещи можно оставить и забрать на ресепшене.',
 'ko': '시내 중심가뿐 아니라 아미아나(Amiana), 알리부(Alibu) 등 나트랑 시내 주변 리조트에서도 수거·배달합니다. 리조트 이름과 객실 번호를 보내 주시면 거리별 배달비와 수거 시간을 안내해 드리며, 리조트 프런트에서 맡기고 받으실 수 있습니다.',
 'zh': '除了市中心，Blue Laundry 也为芽庄市周边的度假村提供上门取送，例如 Amiana、Alibu 以及市区附近的其他度假村。请发送度假村名称和房号，我们会按距离报取送费并约定取衣时间，衣物可在度假村前台交接。',
 'ja': '市の中心部だけでなく、アミアナ（Amiana）、アリブ（Alibu）など、ニャチャン市周辺のリゾートにも集荷・お届けします。リゾート名と部屋番号をお送りいただければ、距離に応じた配達料と集荷時間をご案内します。リゾートのフロントでのお預け・お受け取りも可能です。',
}
RESORT_TOC = {'vi': 'Giao nhận tại resort quanh Nha Trang', 'en': 'Pickup at resorts around Nha Trang', 'ru': 'Курортные отели вокруг Нячанга',
              'ko': '주변 리조트 수거·배달', 'zh': '周边度假村取送', 'ja': '周辺リゾートへの集荷'}
for _l in RESORT_P:
    _sec = f'<h2 id="{_l}-5">{RESORT_H[_l]}</h2>\n<p>{RESORT_P[_l]}</p>\n'
    # a1: full section + table-of-contents entry
    _b = A['a1'][_l]['body']
    _b = _b.replace('</ol></div>', f'<li><a href="#{_l}-5">{RESORT_TOC[_l]}</a></li></ol></div>', 1)
    A['a1'][_l]['body'] = _b.replace('<div class="box">', _sec + '<div class="box">', 1)
    # a2 (prices) and a3 (beach tips): same section before the closing box
    for _a in ('a2', 'a3'):
        A[_a][_l]['body'] = A[_a][_l]['body'].replace('<div class="box">', _sec.replace(f' id="{_l}-5"', ''), 1).replace(_sec.replace(f' id="{_l}-5"', ''), _sec.replace(f' id="{_l}-5"', '') + '<div class="box">', 1)
