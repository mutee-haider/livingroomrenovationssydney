// Mobile menu toggle and quote-form "sent" notice. No tracking, no dependencies.
(function () {
  var btn = document.querySelector('.menu-toggle');
  var nav = document.getElementById('mobile-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }
  if (/[?&]sent=1/.test(location.search)) {
    var n = document.getElementById('sent-notice');
    if (n) n.hidden = false;
  }
})();
