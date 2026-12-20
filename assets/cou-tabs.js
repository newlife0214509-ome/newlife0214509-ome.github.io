/* 2026-12-20: 쿠우(Cou) 탭 섹션 — 바닐라 JS. tab 버튼(data-cou-tab)과 패널(data-cou-panel),
   준비 중 안내 토글(data-cou-note → data-cou-note-for)을 한 페이지 안에서 모두 처리한다. */
(function () {
  function initCouTabs(root) {
    var tabs = Array.prototype.slice.call(root.querySelectorAll('[data-cou-tab]'));
    var panels = Array.prototype.slice.call(root.querySelectorAll('[data-cou-panel]'));
    if (!tabs.length) return;

    function activate(name, focus) {
      tabs.forEach(function (t) {
        var on = t.getAttribute('data-cou-tab') === name;
        t.classList.toggle('is-active', on);
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.setAttribute('tabindex', on ? '0' : '-1');
        if (on && focus) t.focus();
      });
      panels.forEach(function (p) {
        var on = p.getAttribute('data-cou-panel') === name;
        p.classList.toggle('is-active', on);
        if (on) { p.removeAttribute('hidden'); } else { p.setAttribute('hidden', ''); }
      });
    }

    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { activate(t.getAttribute('data-cou-tab'), false); });
      t.addEventListener('keydown', function (e) {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        e.preventDefault();
        var next = (i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length;
        activate(tabs[next].getAttribute('data-cou-tab'), true);
      });
    });

    Array.prototype.slice.call(root.querySelectorAll('[data-cou-note]')).forEach(function (btn) {
      btn.addEventListener('click', function () {
        var note = root.querySelector('[data-cou-note-for="' + btn.getAttribute('data-cou-note') + '"]');
        if (note) note.hidden = !note.hidden;
      });
    });
  }

  Array.prototype.slice.call(document.querySelectorAll('[data-cou-tabs]')).forEach(initCouTabs);
})();
