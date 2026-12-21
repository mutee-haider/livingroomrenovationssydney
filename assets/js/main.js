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

// Quote form: sends to Web3Forms first, FormSubmit as automatic backup, and
// keeps a copy in the browser with a ready-made email if both services fail.
(function () {
  document.querySelectorAll('form.quote-form').forEach(function (form) {
    var status = form.querySelector('.form-status');
    var btn = form.querySelector('button[type=submit]');
    function show(msg, ok) { status.hidden = false; status.className = 'form-status ' + (ok ? 'ok' : 'err'); status.innerHTML = msg; }
    function post(url, body) {
      return fetch(url, { method: 'POST', body: body, headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) {
          if (!r.ok || j.success === false || j.success === 'false') throw new Error('failed'); return j; }); });
    }
    form.addEventListener('submit', function (e) {
      if (!window.fetch || !window.FormData) return; // plain HTML post still works
      e.preventDefault();
      if (form.querySelector('[name=_honey]').value) return;
      btn.disabled = true; var label = btn.textContent; btn.textContent = 'Sending...';
      var data = new FormData(form);
      var key = form.dataset.w3f;
      var first;
      if (key) {
        var w = new FormData();
        data.forEach(function (v, k) { if (k.charAt(0) !== '_' && !(v instanceof File)) w.append(k, v); });
        w.append('access_key', key); w.append('subject', 'New living room renovation enquiry'); w.append('from_name', 'Website quote form');
        var hasPhoto = data.get('attachment') && data.get('attachment').size;
        if (hasPhoto) w.append('note', 'Customer attached a photo: it arrives in a second email through FormSubmit.');
        first = post('https://api.web3forms.com/submit', w).then(function (j) {
          if (hasPhoto) post('https://formsubmit.co/ajax/' + form.dataset.email, data).catch(function () {});
          return j; });
      } else { first = Promise.reject(); }
      first.catch(function () { return post('https://formsubmit.co/ajax/' + form.dataset.email, data); })
        .then(function () {
          form.reset(); show('Thanks, your enquiry has been sent. We usually reply by email within one business day.', true);
        })
        .catch(function () {
          var lines = []; data.forEach(function (v, k) { if (k.charAt(0) !== '_' && !(v instanceof File)) lines.push(k + ': ' + v); });
          try { localStorage.setItem('lrrs-unsent-enquiry', JSON.stringify({ at: new Date().toString(), lines: lines })); } catch (x) {}
          var href = 'mailto:' + form.dataset.email + '?subject=' + encodeURIComponent('Living room renovation enquiry') + '&body=' + encodeURIComponent(lines.join('\n'));
          show('Sorry, our form service didn\'t respond. Your details are kept on this page, nothing is lost. <a href="' + href + '">Send them by email in one click</a>, or email ' + form.dataset.email + '.', false);
        })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });
})();
