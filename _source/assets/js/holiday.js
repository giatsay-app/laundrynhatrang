/* Blue Laundry — festive ticker: greets visitors around international (solar-calendar) holidays.
   Runs entirely in the browser, so it changes by itself every year. Preview any greeting with ?holiday=xmas */
(function () {
  var d = document, lang = (d.documentElement.lang || 'vi').slice(0, 2);
  // today's date in Vietnam
  var p = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Ho_Chi_Minh', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()).split('-');
  var Y = +p[0], today = Date.UTC(Y, +p[1] - 1, +p[2]);
  function day(y, m, dd) { return Date.UTC(y, m - 1, dd); }
  function nthSunday(y, m, n) { var first = new Date(Date.UTC(y, m - 1, 1)).getUTCDay(); return day(y, m, 1 + (7 - first) % 7 + 7 * (n - 1)); }
  function easter(y) { var a = y % 19, b = Math.floor(y / 100), c = y % 100, dd = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - dd - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451), mo = Math.floor((h + l - 7 * m + 114) / 31), da = ((h + l - 7 * m + 114) % 31) + 1; return day(y, mo, da); }
  var D = 864e5;
  function win(center, before, after) { return [center - before * D, center + after * D]; }
  // [id, start, end, theme]
  function list(y) {
    return [
      ['newyear', day(y - 1, 12, 27), day(y, 1, 3), 'gold', y],
      ['newyear', day(y, 12, 27), day(y + 1, 1, 3), 'gold', y + 1],
      ['valentine'].concat(win(day(y, 2, 14), 4, 0), ['rose']),
      ['women'].concat(win(day(y, 3, 8), 3, 0), ['rose']),
      ['easter'].concat(win(easter(y), 2, 1), ['spring']),
      ['earth'].concat(win(day(y, 4, 22), 1, 0), ['green']),
      ['labour'].concat(win(day(y, 5, 1), 2, 0), ['sea']),
      ['mother'].concat(win(nthSunday(y, 5, 2), 3, 0), ['rose']),
      ['children'].concat(win(day(y, 6, 1), 3, 0), ['spring']),
      ['father'].concat(win(nthSunday(y, 6, 3), 3, 0), ['sea']),
      ['tourism'].concat(win(day(y, 9, 27), 2, 0), ['sea']),
      ['halloween'].concat(win(day(y, 10, 31), 4, 0), ['night']),
      ['xmas', day(y, 12, 10), day(y, 12, 26), 'xmas']
    ];
  }
  var T = {
    newyear: { vi: 'Chúc mừng năm mới {Y}! Blue Laundry chúc bạn một năm mới an khang, thịnh vượng và nhiều chuyến đi vui vẻ.', en: 'Happy New Year {Y}! Blue Laundry wishes you health, happiness and many wonderful trips.', ru: 'С Новым {Y} годом! Blue Laundry желает вам здоровья, счастья и чудесных путешествий.', ko: '{Y}년 새해 복 많이 받으세요! Blue Laundry가 건강과 행복, 즐거운 여행을 기원합니다.', zh: '{Y} 新年快乐！Blue Laundry 祝您身体健康、万事如意、旅途愉快。', ja: '{Y}年 明けましておめでとうございます！Blue Laundry は皆さまの健康と幸せ、楽しい旅をお祈りします。' },
    valentine: { vi: 'Chúc mừng ngày Valentine 14/2! Chúc bạn và người thương có những khoảnh khắc ngọt ngào ở Nha Trang.', en: 'Happy Valentine’s Day! Wishing you and your loved one sweet moments in Nha Trang.', ru: 'С Днём святого Валентина! Желаем вам и любимым нежных моментов в Нячанге.', ko: '해피 발렌타인데이! 사랑하는 사람과 나트랑에서 달콤한 추억 만드세요.', zh: '情人节快乐！祝您和爱人在芽庄度过甜蜜时光。', ja: 'ハッピーバレンタイン！大切な人とニャチャンで素敵な時間をお過ごしください。' },
    women: { vi: 'Chúc mừng Ngày Quốc tế Phụ nữ 8/3! Chúc các chị em luôn xinh đẹp, hạnh phúc và rạng rỡ.', en: 'Happy International Women’s Day! Wishing every woman joy, health and success.', ru: 'С Международным женским днём 8 Марта! Счастья, красоты и весны!', ko: '세계 여성의 날을 축하합니다! 모든 여성분들의 행복과 건강을 기원합니다.', zh: '三八国际妇女节快乐！祝所有女性美丽、幸福、健康。', ja: '国際女性デーおめでとうございます！すべての女性に幸せと健康を。' },
    easter: { vi: 'Chúc mừng lễ Phục Sinh! Chúc bạn một mùa xuân an lành và vui tươi.', en: 'Happy Easter! Wishing you a joyful and peaceful spring.', ru: 'Светлой Пасхи! Мира, радости и тепла вам и вашим близким.', ko: '행복한 부활절 되세요! 평화롭고 즐거운 봄을 기원합니다.', zh: '复活节快乐！祝您春日平安喜乐。', ja: 'ハッピーイースター！穏やかで楽しい春をお過ごしください。' },
    earth: { vi: 'Ngày Trái Đất 22/4: cùng giữ biển Nha Trang luôn xanh và sạch!', en: 'Happy Earth Day! Let’s keep Nha Trang’s beaches clean and blue.', ru: 'С Днём Земли! Давайте беречь чистоту пляжей Нячанга.', ko: '지구의 날! 나트랑의 바다를 함께 깨끗하게 지켜요.', zh: '世界地球日！一起守护芽庄干净的海滩。', ja: 'アースデイ！ニャチャンの海をいつまでもきれいに。' },
    labour: { vi: 'Chúc mừng Ngày Quốc tế Lao động 1/5! Chúc bạn kỳ nghỉ lễ thật vui ở Nha Trang.', en: 'Happy International Workers’ Day! Enjoy your holiday in Nha Trang.', ru: 'С Праздником Весны и Труда 1 Мая! Отличного отдыха в Нячанге!', ko: '근로자의 날을 축하합니다! 나트랑에서 즐거운 연휴 보내세요.', zh: '五一国际劳动节快乐！祝您在芽庄假期愉快。', ja: 'メーデーおめでとうございます！ニャチャンで楽しい休日を。' },
    mother: { vi: 'Chúc mừng Ngày của Mẹ! Gửi lời yêu thương đến tất cả những người mẹ.', en: 'Happy Mother’s Day! Love and thanks to every mom.', ru: 'С Днём матери! Любви и благодарности всем мамам.', ko: '어머니의 날을 축하합니다! 모든 어머니께 사랑과 감사를.', zh: '母亲节快乐！向所有母亲致以爱与感谢。', ja: '母の日おめでとうございます！すべてのお母さんに感謝を。' },
    children: { vi: 'Chúc mừng Ngày Quốc tế Thiếu nhi 1/6! Chúc các bé một mùa hè thật vui ở biển.', en: 'Happy International Children’s Day! Have a fun summer by the sea, kids!', ru: 'С Днём защиты детей! Весёлого лета у моря!', ko: '국제 어린이날을 축하합니다! 바다에서 즐거운 여름 보내세요.', zh: '六一国际儿童节快乐！祝小朋友们在海边度过快乐夏天。', ja: '国際子どもの日おめでとう！海で楽しい夏を過ごしてね。' },
    father: { vi: 'Chúc mừng Ngày của Cha! Cảm ơn những người cha luôn lặng lẽ yêu thương.', en: 'Happy Father’s Day! Thank you to every dad.', ru: 'С Днём отца! Спасибо всем папам.', ko: '아버지의 날을 축하합니다! 모든 아버지께 감사드립니다.', zh: '父亲节快乐！感谢每一位父亲。', ja: '父の日おめでとうございます！すべてのお父さんに感謝を。' },
    tourism: { vi: 'Chúc mừng Ngày Du lịch Thế giới 27/9! Cảm ơn bạn đã chọn Nha Trang và Blue Laundry.', en: 'Happy World Tourism Day! Thank you for choosing Nha Trang and Blue Laundry.', ru: 'С Всемирным днём туризма! Спасибо, что выбрали Нячанг и Blue Laundry.', ko: '세계 관광의 날! 나트랑과 Blue Laundry를 찾아 주셔서 감사합니다.', zh: '世界旅游日快乐！感谢您选择芽庄和 Blue Laundry。', ja: '世界観光の日！ニャチャンと Blue Laundry を選んでいただきありがとうございます。' },
    halloween: { vi: 'Happy Halloween! Chúc bạn một đêm lễ hội thật vui và… quần áo vẫn sạch thơm.', en: 'Happy Halloween! Have a spooky night – we’ll keep your clothes fresh.', ru: 'Счастливого Хэллоуина! Весёлой ночи — а свежесть одежды мы берём на себя.', ko: '해피 할로윈! 즐거운 밤 보내세요. 옷은 저희가 깨끗하게!', zh: '万圣节快乐！尽情狂欢，衣服交给我们。', ja: 'ハッピーハロウィン！楽しい夜を。お洋服は私たちがきれいにします。' },
    xmas: { vi: 'Giáng sinh an lành! Blue Laundry chúc bạn và gia đình mùa lễ ấm áp, hạnh phúc.', en: 'Merry Christmas from Blue Laundry! Wishing you a warm and joyful holiday season.', ru: 'С Рождеством! Blue Laundry желает вам тёплых и радостных праздников.', ko: '메리 크리스마스! Blue Laundry가 따뜻하고 행복한 연말을 기원합니다.', zh: '圣诞快乐！Blue Laundry 祝您和家人节日温馨、幸福。', ja: 'メリークリスマス！Blue Laundry より、温かく楽しい季節をお祈りします。' }
  };
  var CTA = { vi: 'Đặt lịch giặt sấy', en: 'Book laundry', ru: 'Заказать стирку', ko: '세탁 예약', zh: '预约洗衣', ja: 'ランドリーを予約' };
  var CLOSE = { vi: 'Đóng', en: 'Close', ru: 'Закрыть', ko: '닫기', zh: '关闭', ja: '閉じる' };
  var force = (location.search.match(/[?&]holiday=(\w+)/) || [])[1];
  var hit = null, L = list(Y);
  for (var i = 0; i < L.length; i++) {
    var h = L[i];
    if (force ? h[0] === force : (today >= h[1] && today <= h[2])) { hit = h; if (!force) break; }
  }
  if (!hit) return;
  var id = hit[0], key = 'bl_hol_' + id + '_' + Y;
  try { if (!force && sessionStorage.getItem(key)) return; } catch (e) {}
  var msg = ((T[id] || {})[lang] || T[id].en).replace('{Y}', hit[4] || Y);
  var book = d.querySelector('.btn-book') || d.querySelector('.menu-cta a');
  var href = book ? book.getAttribute('href') : '#';
  var bar = d.createElement('div');
  bar.className = 'holiday-bar hb-' + hit[3];
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', msg);
  var star = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2l2.4 7.2H22l-6.2 4.5 2.4 7.3-6.2-4.5-6.2 4.5 2.4-7.3L2 9.2h7.6z"/></svg>';
  var item = '<span class="hb-item">' + star + '<span></span><a></a></span>';
  bar.innerHTML = '<div class="hb-track" aria-hidden="true">' + item + item + item + item + '</div><button type="button" class="hb-close"></button>';
  bar.querySelectorAll('.hb-item > span').forEach(function (s) { s.textContent = msg; });
  bar.querySelectorAll('.hb-item a').forEach(function (a) { a.textContent = CTA[lang] || CTA.en; a.href = href; a.tabIndex = -1; });
  var cl = bar.querySelector('.hb-close'); cl.textContent = '×'; cl.setAttribute('aria-label', CLOSE[lang] || CLOSE.en);
  cl.addEventListener('click', function () {
    bar.classList.add('hb-hide');
    try { sessionStorage.setItem(key, '1'); } catch (e) {}
    setTimeout(function () { bar.remove(); }, 450);
  });
  var hdr = d.querySelector('.site-header'); hdr ? hdr.parentNode.insertBefore(bar, hdr) : d.body.insertBefore(bar, d.body.firstChild);
  if (hit[3] === 'xmas' && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    for (var s = 0; s < 22; s++) {
      var f = d.createElement('i'); f.className = 'hb-snow';
      f.style.cssText = 'left:' + (Math.random() * 100) + '%;animation-duration:' + (3 + Math.random() * 4) + 's;animation-delay:' + (-Math.random() * 6) + 's;opacity:' + (.4 + Math.random() * .6);
      bar.appendChild(f);
    }
  }
})();
