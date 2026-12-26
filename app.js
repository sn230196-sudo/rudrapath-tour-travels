(() => {
  const S = window.SITE || {};
  const $ = id => document.getElementById(id);

  if (S.upi && $('upi-id')) $('upi-id').textContent = 'Our UPI ID: ' + S.upi;

  const extra = $('contact-extra');
  if (extra) {
    [['Phone', S.phone, S.phone && 'tel:' + S.phone.replace(/[^+\d]/g, '')],
     ['WhatsApp', S.whatsapp && '+' + S.whatsapp, S.whatsapp && 'https://wa.me/' + S.whatsapp],
     ['Email', S.email, S.email && 'mailto:' + S.email],
     ['Office', S.address, '']].filter(x => x[1]).forEach(([title, text, href]) => {
      const card = document.createElement('div'); card.className = 'panel';
      const h = document.createElement('h3'); h.textContent = title;
      const p = document.createElement('p');
      const v = document.createElement(href ? 'a' : 'span'); v.textContent = text; if (href) v.href = href;
      p.append(v); card.append(h, p); extra.append(card);
    });
  }

  const form = $('rform');
  if (!form) return;
  const toForm = () => $('book').scrollIntoView();
  const today = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  $('s-date').min = $('r-date').min = today;

  $('search').addEventListener('submit', e => {
    e.preventDefault();
    if (window.planTrip && window.TRIPS[$('s-dest').value]) { window.planTrip($('s-dest').value, $('s-date').value, $('s-pax').value); return; }
    $('r-dest').value = $('s-dest').value; $('r-date').value = $('s-date').value; $('r-pax').value = $('s-pax').value;
    window.attachPlan(''); toForm();
  });
  document.querySelectorAll('.book').forEach(b => b.addEventListener('click', () => { if ($('r-dest').value !== b.dataset.dest) window.attachPlan(''); $('r-dest').value = b.dataset.dest; toForm(); }));
  document.querySelectorAll('.plan').forEach(b => b.addEventListener('click', () => window.planTrip(b.dataset.dest)));
  window.attachPlan = t => { $('r-plan').value = t; $('r-planbox').hidden = !t; $('r-fallback').hidden = true; status(''); };
  window.attachedPlan = () => $('r-plan').value;
  $('r-unplan').addEventListener('click', () => window.attachPlan(''));
  $('r-dest').addEventListener('change', () => window.attachPlan(''));
  document.querySelectorAll('.filter').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.filter').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    document.querySelectorAll('.dest').forEach(c => { c.hidden = b.dataset.cat !== 'All' && c.dataset.cat !== b.dataset.cat; });
  }));

  const text = () => ['Trip request for Rudrapath Tour & Travels',
    ...[['Destination', 'r-dest'], ['From', 'r-from'], ['Date', 'r-date'], ['Date flexibility', 'r-flex'], ['Days', 'r-days'], ['Travellers', 'r-pax'], ['Travel by', 'r-mode'], ['Hotel', 'r-hotel'], ['Budget per person (₹)', 'r-budget'], ['Meals', 'r-meals'], ['Local transport', 'r-local'], ['Payment plan', 'r-pay'], ['Payment method', 'r-paym'], ['Trip type', 'r-type'], ['Name', 'r-name'], ['Mobile', 'r-phone'], ['Notes', 'r-notes']]
      .map(([k, id]) => $(id).value.trim() && k + ': ' + $(id).value.trim()).filter(Boolean),
    ...[[...document.querySelectorAll('[name=extras]:checked')].map(x => x.value).join(', ')].filter(Boolean).map(x => 'Extras: ' + x),
    ...($('r-plan').value ? ['', 'My plan', $('r-plan').value] : [])].join('\n');
  const status = (msg, cls) => { $('r-status').textContent = msg; $('r-status').className = 'status ' + (cls || ''); };
  const fillLinks = () => {
    if (S.whatsapp) { $('r-wa').href = 'https://wa.me/' + S.whatsapp + '?text=' + encodeURIComponent(text()); $('r-wa').hidden = false; }
    if (!S.email) return;
    const subject = encodeURIComponent('Trip request: ' + $('r-dest').value + ', ' + $('r-name').value.trim()), body = encodeURIComponent(text().replace(/\n/g, '\r\n'));
    $('r-mail').href = 'mailto:' + S.email + '?subject=' + subject + '&body=' + body;
    $('r-gmail').href = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + encodeURIComponent(S.email) + '&su=' + subject + '&body=' + body;
    $('r-mail').hidden = $('r-gmail').hidden = false;
  };
  const fallback = msg => { fillLinks(); $('r-text').value = text(); $('r-fallback').hidden = false; status(msg); };

  form.addEventListener('submit', async e => {
    e.preventDefault();
    if ($('r-phone').value.replace(/\D/g, '').length < 7) { status('Enter a valid mobile number.', 'err'); $('r-phone').focus(); return; }
    if (S.netlifyForms) {
      try {
        const res = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() });
        if (!res.ok) throw new Error(res.status);
        form.reset(); window.attachPlan(''); status('Request sent. We will contact you with a plan and quote.', 'ok'); return;
      } catch (err) { fallback('That did not send. Please copy your request and message it to us.'); return; }
    }
    if (S.whatsapp) {
      fallback('One more step: press Send in WhatsApp to reach us. If WhatsApp did not open, use a button below.');
      $('r-wa').click();
    } else if (S.email) {
      fallback('One more step: press Send in your email to reach us at ' + S.email + '. If your email did not open, use a button below.');
      $('r-mail').click();
    } else fallback('Not sent yet. Copy the request below and send it to us.');
  });
  $('r-copy').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText($('r-text').value); status('Copied. Now paste it in a message to us.', 'ok'); }
    catch (err) { $('r-text').select(); status('Select the text and copy it.', 'err'); }
  });
})();
