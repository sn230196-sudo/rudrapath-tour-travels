(() => {
  const T = window.TRIPS, $ = id => document.getElementById(id);
  if (!T || !$('pform')) return;
  const KEY = 'rudrapath.plan.v1', MAX = 20;
  const FIELDS = ['p-dest', 'p-from', 'p-date', 'p-days', 'p-adults', 'p-kids', 'p-stay', 'p-mode', 'p-flex', 'b-room', 'b-food', 'b-road', 'b-misc'];
  let plan = null; // { dest, from, date, adults, kids, stay, days: [text] }

  const el = (tag, props, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  const int = (id, lo, hi) => Math.min(hi, Math.max(lo, parseInt($(id).value, 10) || lo));
  const dateOf = i => { if (!plan.date) return ''; const d = new Date(plan.date + 'T12:00'); d.setDate(d.getDate() + i); return d.toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'short' }); };
  const people = () => plan.adults + (plan.adults === 1 ? ' adult' : ' adults') + (plan.kids ? ', ' + plan.kids + (plan.kids === 1 ? ' child' : ' children') : '');
  const rooms = () => Math.ceil(plan.adults / 2);
  const nights = () => Math.max(0, plan.days.length - 1);
  const count = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const core = t => t.days.filter(d => !d.extra).length;

  function makeDays(t, n) {
    const extra = n - core(t);
    const days = t.days.filter(d => d.extra <= extra).map(d => d.t);
    while (days.length < n) days.splice(days.length - 1, 0, 'Free day to rest or explore');
    return days;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify({ plan, f: Object.fromEntries(FIELDS.map(i => [i, $(i).value])) })); } catch (e) {} }

  function build() {
    const dest = $('p-dest').value, t = T[dest];
    if (!t) {
      $('p-out').hidden = true; plan = null; save();
      $('p-status').textContent = 'We plan other places by hand. Tell us where in the booking form below.';
      return false;
    }
    const asked = int('p-days', 1, MAX), n = Math.max(asked, core(t));
    $('p-days').value = n; $('p-adults').value = int('p-adults', 1, 60); $('p-kids').value = int('p-kids', 0, 30);
    plan = { dest, from: $('p-from').value.trim(), date: $('p-date').value, adults: +$('p-adults').value, kids: +$('p-kids').value, stay: $('p-stay').value, days: makeDays(t, n) };
    $('p-status').textContent = asked < n ? dest + ' needs at least ' + n + ' days, so we made a ' + n + '-day plan.' : 'Your plan is ready.';
    draw(); save();
    return true;
  }

  function draw() {
    const t = T[plan.dest];
    $('p-out').hidden = false;
    $('p-title').textContent = plan.dest + ', ' + count(plan.days.length, 'day');
    $('p-meta').textContent = [plan.from && 'From ' + plan.from, plan.date && 'Starts ' + dateOf(0), people(), count(rooms(), 'room') + ' suggested', 'Best time: ' + t.best].filter(Boolean).join(' · ');
    const m = plan.date ? +plan.date.slice(5, 7) : 0;
    const warn = !m ? '' : t.closed.includes(m) ? t.closedNote : t.note[m] || (t.good.includes(m) ? '' : 'This is outside the best season. Best time: ' + t.best + '.');
    $('p-season').textContent = warn; $('p-season').hidden = !warn;
    $('p-reach').textContent = 'Getting there: ' + t.reach;
    $('p-list').replaceChildren(...plan.days.map(row));
    $('p-add').disabled = plan.days.length >= MAX;
    const L = t.stays.filter(s => !plan.stay || s[2] === plan.stay);
    $('p-stays').replaceChildren(...(L.length ? L.map(([n, a, k]) => el('li', {}, el('a', { href: 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(n + ' ' + a), target: '_blank', rel: 'noopener', textContent: n }), ' (' + k + ', ' + a + ')'))
      : [el('li', { textContent: 'No ' + plan.stay.toLowerCase() + ' on our list here yet. Ask us for options.' })]));
    $('p-pack').replaceChildren(...t.pack.map(x => el('li', { textContent: x })));
    $('p-fares').replaceChildren(...t.travel.map(([m, r, price]) => el('li', { className: m === $('p-mode').value ? 'picked' : '' }, m + ', ' + r + ': ' + price)));
    mine();
    budget();
  }

  // Links to check fares from the visitor's own city
  function mine() {
    const from = plan.from, box = $('p-mine');
    if (!from || /^(new )?delhi$/i.test(from)) { box.replaceChildren(); return; }
    const q = w => encodeURIComponent(w + ' from ' + from + ' to ' + plan.dest);
    const a = (text, href) => el('a', { textContent: text, href, target: '_blank', rel: 'noopener' });
    box.replaceChildren(el('b', { textContent: 'Starting from ' + from + '? Check fares:' }), a('Flights', 'https://www.google.com/travel/flights?q=' + q('Flights')), a('Trains', 'https://www.google.com/search?q=' + q('Train fare')), a('Buses', 'https://www.google.com/search?q=' + q('Bus fare')));
  }

  function row(text, i) {
    const input = el('input', { type: 'text', value: text, maxLength: 120 });
    input.setAttribute('aria-label', 'Plan for day ' + (i + 1));
    input.addEventListener('input', () => { plan.days[i] = input.value; changed(); save(); });
    const btn = (label, name, off, fn) => { const b = el('button', { type: 'button', textContent: label, disabled: off }); b.setAttribute('aria-label', name + ' day ' + (i + 1)); b.title = name; b.addEventListener('click', () => { fn(); edited(); }); return b; };
    const swap = j => { [plan.days[i], plan.days[j]] = [plan.days[j], plan.days[i]]; };
    return el('div', { className: 'pday' }, el('div', { className: 'n' }, el('b', { textContent: 'Day ' + (i + 1) }), el('span', { className: 'meta', textContent: dateOf(i) })), input,
      el('div', { className: 'tools' }, btn('↑', 'Move up', i === 0, () => swap(i - 1)), btn('↓', 'Move down', i === plan.days.length - 1, () => swap(i + 1)), btn('×', 'Remove', plan.days.length === 1, () => plan.days.splice(i, 1))));
  }
  function edited() { $('p-days').value = plan.days.length; draw(); changed(); save(); }
  function changed() { $('p-status2').textContent = window.attachedPlan && window.attachedPlan() ? 'Plan changed. Press "Get a quote for this plan" again to send the new version.' : ''; }

  function total() {
    const v = id => Math.max(0, +$(id).value || 0), n = plan.adults + plan.kids;
    return v('b-room') * rooms() * nights() + v('b-food') * n * plan.days.length + v('b-road') + v('b-misc');
  }
  const inr = n => '₹' + Math.round(n).toLocaleString('en-IN');
  function budget() {
    const s = total(), n = plan.adults + plan.kids;
    $('b-total').textContent = s ? 'Your estimate: ' + inr(s) + ' in total, ' + inr(s / n) + ' per person (' + count(rooms(), 'room') + ', ' + count(nights(), 'night') + ').' : '';
  }
  const planText = () => [plan.dest + ', ' + count(plan.days.length, 'day') + ', ' + people(), ...plan.days.map((d, i) => 'Day ' + (i + 1) + (plan.date ? ' (' + dateOf(i) + ')' : '') + ': ' + (d.trim() || 'Free day')), $('p-flex').value ? 'Date flexibility: ' + $('p-flex').value : '', $('p-mode').value ? 'Travel by: ' + $('p-mode').value : '', total() ? 'My budget estimate: ' + inr(total()) : ''].filter(Boolean).join('\n');

  $('pform').addEventListener('submit', e => { e.preventDefault(); if (build()) { changed(); $('p-title').focus({ preventScroll: true }); $('p-out').scrollIntoView({ block: 'nearest' }); } });
  $('p-dest').addEventListener('change', () => { const t = T[$('p-dest').value]; if (t) $('p-days').value = core(t); });
  $('p-mode').addEventListener('change', () => { if (plan) { draw(); changed(); } save(); });
  $('p-flex').addEventListener('change', () => { if (plan) changed(); save(); });
  $('p-add').addEventListener('click', () => { plan.days.push('Free day to rest or explore'); edited(); });
  $('p-reset').addEventListener('click', () => { const t = T[plan.dest]; plan.days = makeDays(t, Math.max(plan.days.length, core(t))); edited(); });
  ['b-room', 'b-food', 'b-road', 'b-misc'].forEach(i => $(i).addEventListener('input', () => { budget(); save(); }));
  $('p-copy').addEventListener('click', async () => { try { await navigator.clipboard.writeText(planText()); $('p-status2').textContent = 'Plan copied.'; } catch (e) { $('p-status2').textContent = 'Copy was blocked by your browser.'; } });
  $('p-send').addEventListener('click', () => {
    $('r-dest').value = plan.dest; if (plan.from) $('r-from').value = plan.from; $('r-date').value = plan.date;
    $('r-days').value = plan.days.length; $('r-pax').value = plan.adults + plan.kids;
    $('r-mode').value = $('p-mode').value; $('r-flex').value = $('p-flex').value; window.attachPlan(planText()); $('p-status2').textContent = '';
    $('book').scrollIntoView();
  });

  // Used by the search box and by #plan-<destination> links
  window.planTrip = (dest, date, adults) => {
    $('p-dest').value = dest; if (T[dest]) $('p-days').value = core(T[dest]);
    if (date != null) $('p-date').value = date; if (adults) $('p-adults').value = adults;
    build(); $('planner').scrollIntoView();
  };
  const fromHash = () => { const s = location.hash.replace('#plan-', ''), d = Object.keys(T).find(k => T[k].slug === s); if (d) window.planTrip(d); return !!d; };

  const now = new Date(); $('p-date').min = new Date(now - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  $('p-days').value = core(T[$('p-dest').value]);
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (s && s.plan && T[s.plan.dest] && Array.isArray(s.plan.days)) { FIELDS.forEach(i => { if (s.f[i] != null) $(i).value = s.f[i]; }); plan = s.plan; draw(); }
  } catch (e) { plan = null; $('p-out').hidden = true; }
  fromHash(); addEventListener('hashchange', fromHash);
})();
