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

// Quote form: sends to Web3Forms by fetch. If it can't be reached, the
// customer's details stay in the form and a one-click email is offered.
(function () {
  document.querySelectorAll('form.quote-form').forEach(function (form) {
    var status = form.querySelector('.form-status');
    var btn = form.querySelector('button[type=submit]');
    function show(msg, ok) { status.hidden = false; status.className = 'form-status ' + (ok ? 'ok' : 'err'); status.innerHTML = msg; }
    form.addEventListener('submit', function (e) {
      if (!window.fetch || !window.FormData) return; // plain HTML post still works
      e.preventDefault();
      if (form.querySelector('[name=botcheck]').checked) return;
      btn.disabled = true; var label = btn.textContent; btn.textContent = 'Sending...';
      var data = new FormData(form); data.delete('redirect');
      function send(body) {
        return fetch(form.action, { method: 'POST', body: body, headers: { Accept: 'application/json' } })
          .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.success) throw new Error('failed'); }); });
      }
      var file = data.get('attachment');
      send(data).catch(function (err) {
        // If the plan refuses the photo, still deliver the enquiry without it.
        if (!(file && file.size)) throw err;
        var lite = new FormData(form); lite.delete('redirect'); lite.delete('attachment');
        lite.append('note', 'Customer tried to attach a photo, but it could not be uploaded. Ask them to reply by email with photos.');
        return send(lite);
      })
        .then(function () { form.reset(); show('Thanks, your enquiry has been sent. We usually reply by email within one business day.', true); })
        .catch(function () {
          var skip = { access_key: 1, subject: 1, from_name: 1, botcheck: 1, attachment: 1 }, lines = [];
          data.forEach(function (v, k) { if (!skip[k]) lines.push(k + ': ' + v); });
          try { localStorage.setItem('lrrs-unsent-enquiry', JSON.stringify({ at: new Date().toString(), lines: lines })); } catch (x) {}
          var href = 'mailto:' + form.dataset.email + '?subject=' + encodeURIComponent('Living room renovation enquiry') + '&body=' + encodeURIComponent(lines.join('\n'));
          show('Sorry, the form couldn\'t send just now. Your details are still here, nothing is lost. <a href="' + href + '">Send them by email in one click</a>, or email ' + form.dataset.email + '.', false);
        })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });
})();
