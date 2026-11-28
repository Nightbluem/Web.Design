(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.add('js');
  function savedLanguage() { try { return localStorage.getItem('lang'); } catch (_) { return null; } }
  function setLanguage(lang) {
    root.lang = lang;
    document.querySelectorAll('option[data-tr][data-en]').forEach(function (option) { option.textContent = option.dataset[lang]; });
    document.querySelectorAll('[data-lang]').forEach(function (button) { button.setAttribute('aria-pressed', String(button.dataset.lang === lang)); });
    document.querySelectorAll('[data-title-tr]').forEach(function (element) { document.title = element.dataset[lang === 'en' ? 'titleEn' : 'titleTr']; });
    try { localStorage.setItem('lang', lang); } catch (_) {}
  }
  setLanguage(savedLanguage() === 'en' ? 'en' : 'tr');
  document.querySelectorAll('[data-lang]').forEach(function (button) { button.addEventListener('click', function () { setLanguage(button.dataset.lang); }); });
  var toggle = document.querySelector('.menu-toggle');
  var navigation = document.getElementById('main-nav');
  function closeMenu(restoreFocus) { if (!toggle) return; toggle.setAttribute('aria-expanded', 'false'); navigation.classList.remove('is-open'); if (restoreFocus) toggle.focus(); }
  if (toggle) toggle.addEventListener('click', function () { var open = toggle.getAttribute('aria-expanded') !== 'true'; toggle.setAttribute('aria-expanded', String(open)); navigation.classList.toggle('is-open', open); });
  document.addEventListener('keydown', function (event) { if (event.key === 'Escape' && navigation && navigation.classList.contains('is-open')) closeMenu(true); });
  document.addEventListener('click', function (event) { if (toggle && !event.target.closest('.header-inner')) closeMenu(false); });
  if (navigation) navigation.querySelectorAll('a').forEach(function (link) { link.addEventListener('click', function () { closeMenu(false); }); });
  var desktop = window.matchMedia('(min-width: 851px)');
  if (desktop.addEventListener) desktop.addEventListener('change', function () { closeMenu(false); });

  var form = document.getElementById('project-brief');
  if (!form) return;
  var result = document.getElementById('brief-result');
  var output = document.getElementById('brief-text');
  var feedback = document.getElementById('brief-feedback');
  var draft = '';
  function message(tr, en) { return root.lang === 'en' ? en : tr; }
  function clearResult() { result.hidden = true; feedback.textContent = ''; draft = ''; }
  form.addEventListener('input', clearResult);
  form.addEventListener('change', clearResult);
  form.addEventListener('reset', clearResult);
  document.querySelectorAll('[data-lang]').forEach(function (button) { button.addEventListener('click', clearResult); });
  form.addEventListener('submit', function (event) {
    event.preventDefault();
    if (!form.reportValidity()) return;
    var data = new FormData(form);
    var phase = form.elements.namedItem('phase');
    var phaseLabel = phase.options[phase.selectedIndex];
    var get = function (key) { return String(data.get(key) || '').trim(); };
    draft = [message('PROJE ÖZETİ', 'PROJECT BRIEF'), '',
      message('Proje: ', 'Project: ') + get('project'),
      message('Kuruluş / rol: ', 'Organisation / role: ') + (get('organisation') || '—'),
      message('Aşama: ', 'Stage: ') + (phaseLabel.dataset[root.lang === 'en' ? 'en' : 'tr'] || '—'),
      message('Hedef tarih: ', 'Target date: ') + (get('timeline') || '—'), '',
      message('İhtiyaç ve beklenen teslimler', 'Needs and expected deliverables'), get('needs')].join('\n');
    output.textContent = draft;
    var email = form.dataset.email;
    var share = document.getElementById('brief-email');
    if (email && share) { share.href = 'mailto:' + encodeURIComponent(email) + '?subject=' + encodeURIComponent(message('BIM proje görüşmesi: ', 'BIM project enquiry: ') + get('project')) + '&body=' + encodeURIComponent(draft); share.hidden = false; }
    result.hidden = false;
    result.focus();
    feedback.textContent = message('Özet hazır. Kopyalayabilir veya indirebilirsiniz; henüz gönderilmedi.', 'Your brief is ready to copy or download; it has not been sent.');
  });
  document.getElementById('brief-copy').addEventListener('click', async function () {
    if (!draft) return;
    try {
      if (!navigator.clipboard || !navigator.clipboard.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(draft);
      feedback.textContent = message('Proje özeti kopyalandı.', 'Project brief copied.');
    } catch (_) {
      var range = document.createRange(); range.selectNodeContents(output);
      var selection = window.getSelection(); selection.removeAllRanges(); selection.addRange(range);
      feedback.textContent = message('Özet seçildi. Kopyalamak için Ctrl+C veya ⌘C kullanın.', 'Brief selected. Use Ctrl+C or ⌘C to copy.');
    }
  });
  document.getElementById('brief-download').addEventListener('click', function () {
    if (!draft) return;
    var blob = new Blob(['\uFEFF' + draft], { type: 'text/plain;charset=utf-8' });
    var url = URL.createObjectURL(blob); var link = document.createElement('a');
    link.href = url; link.download = root.lang === 'en' ? 'project-brief.txt' : 'proje-ozeti.txt';
    document.body.appendChild(link); link.click(); link.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    feedback.textContent = message('Proje özeti indirme işlemi başlatıldı.', 'Project brief download started.');
  });
})();
