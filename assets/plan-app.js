// "Continue in the app" on the parental leave calculators (barsel/ and calculators/parental-leave/).
// APP_OPENS_PLANS: set to true when Barselsplan 1.2 is live in the App Store. Until then the button only leads to the App Store,
// because version 1.1 doesn't know barselsplan:// links and Safari would show an error.
(function () {
  const APP_OPENS_PLANS = false;
  const STORE = 'https://apps.apple.com/app/id6846415458', APP_ID = '6846415458';
  if (document.documentElement.classList.contains('nf-embed') || /android/i.test(navigator.userAgent)) return;
  const da = document.documentElement.lang === 'da', L = (d, e) => (da ? d : e), $ = id => document.getElementById(id);
  const iPhone = /iPhone|iPod/.test(navigator.userAgent), hands = APP_OPENS_PLANS && iPhone;
  const share = $('share');
  if (!share) return;
  // Only weeks and the due date, as in the page's own share link. Never the salaries.
  const plan = () => 'barselsplan://plan?' + new URLSearchParams(['due', 'before', 'move', 'start'].map(k => [k, $(k).value]));

  const box = document.createElement('div');
  box.className = 'nf-cont';
  box.innerHTML = hands
    ? `<b>${L('Tag planen med i appen', 'Take the plan with you in the app')}</b>
       <small>${L('Hent Barselsplan først, og kom så tilbage hertil.', 'Get Barselsplan first, then come back here.')}</small>
       <div><a href="${STORE}">1. ${L('Hent appen', 'Get the app')}</a><a class="on" data-open href="${STORE}">2. ${L('Åbn min plan', 'Open my plan')}</a></div>`
    : `<b>${L('Planlæg videre på din iPhone', 'Keep planning on your iPhone')}</b>
       <small>${L('Barselsplan viser fristerne, og når barnet er født, har I en fælles babydagbog. Gratis at hente.', 'Barselsplan shows the deadlines, and once the baby is born you have a shared baby diary. Free to download.')}</small>
       <div><a class="on" href="${STORE}">${L('Hent Barselsplan', 'Get Barselsplan')}</a></div>`;
  share.after(box);

  if (!hands) return;
  const meta = document.querySelector('meta[name="apple-itunes-app"]'), open = box.querySelector('[data-open]');
  const sync = () => {
    open.href = plan();
    if (meta) meta.content = `app-id=${APP_ID}, app-argument=${plan()}`; // Safari's own banner opens the same plan
  };
  document.querySelector('main').addEventListener('input', sync);
  sync();
  setTimeout(sync, 1500); // after the page has filled in the due date
})();
