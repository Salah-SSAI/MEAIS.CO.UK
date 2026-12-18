/* Optional, consent-gated GA4 measurement. No data collection until configured and accepted. */
(() => {
  const permittedEvents = new Set(['experiment_exposure','hero_cta_click','contact_email_click','email_draft_prepared','film_play']);
  const state = { active: false, variant: 'control', experiment: null };
  const track = (name, attributes = {}) => {
    if (!state.active || !permittedEvents.has(name)) return;
    const params = { page_path: window.location.pathname };
    if (state.experiment) {
      params.experiment_id = state.experiment;
      params.variant = state.variant;
    }
    if (['hero','navigation','footer','contact','other'].includes(attributes.location)) params.cta_location = attributes.location;
    window.gtag('event', name, params);
  };
  window.meaisTrack = track;
  const read = key => { try { return localStorage.getItem(key); } catch { return null; } };
  const save = (key, value) => { try { localStorage.setItem(key, value); } catch {} };
  const supported = config => config.provider === 'ga4' && /^G-[A-Z0-9]+$/.test(config.measurement_id || '');
  const referringOrigin = () => { try { return new URL(document.referrer).origin; } catch { return ''; } };
  const pageLocation = () => {
    const clean = new URL(window.location.origin + window.location.pathname);
    const current = new URL(window.location.origin + window.location.pathname + (window.location.search || ''));
    const source = current.searchParams.get('utm_source');
    const medium = current.searchParams.get('utm_medium');
    if (current.searchParams.get('utm_campaign') === 'opensource_ai_setup' &&
        ['linkedin','newsletter','partner'].includes(source) && ['organic_social','email','referral'].includes(medium)) {
      clean.searchParams.set('utm_source', source);
      clean.searchParams.set('utm_medium', medium);
      clean.searchParams.set('utm_campaign', 'opensource_ai_setup');
    }
    return clean.href;
  };

  function load(config) {
    if (state.active) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    // Referrer origin and allowlisted campaign tags only; no arbitrary query values or enquiry content.
    window.gtag('js', new Date());
    window.gtag('config', config.measurement_id, {
      send_page_view: false,
      page_location: pageLocation(),
      page_referrer: referringOrigin(),
      allow_google_signals: false,
      allow_ad_personalization_signals: false
    });
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(config.measurement_id);
    document.head.appendChild(script);
    state.active = true;
    window.gtag('event', 'page_view', {
      page_title: document.title,
      page_location: pageLocation(),
      page_referrer: referringOrigin()
    });
    if (config.experiment?.enabled && config.experiment.id === 'homepage-cta-v1') {
      state.experiment = config.experiment.id;
      const key = 'meais-ab-' + state.experiment;
      let assigned = read(key);
      if (!['control','variant'].includes(assigned)) {
        const bytes = new Uint32Array(1);
        window.crypto.getRandomValues(bytes);
        assigned = bytes[0] % 2 ? 'variant' : 'control';
        save(key, assigned);
      }
      state.variant = assigned;
      const hero = document.querySelector('[data-hero-cta]');
      if (hero) {
        hero.textContent = assigned === 'variant' ? config.experiment.variant : config.experiment.control;
        track('experiment_exposure');
      }
    }
  }

  function consentUI(config) {
    const banner = document.createElement('section');
    banner.className = 'measurement-choice';
    banner.setAttribute('aria-label', 'Optional measurement');
    const message = document.createElement('p');
    message.textContent = 'Allow optional analytics to help us understand page use and compare website messages? You can browse without it.';
    const accept = document.createElement('button');
    accept.className = 'button dark'; accept.textContent = 'Allow analytics';
    const decline = document.createElement('button');
    decline.className = 'button outline'; decline.textContent = 'Continue without analytics';
    accept.addEventListener('click', () => { save('meais-analytics-choice','accepted'); banner.remove(); load(config); });
    decline.addEventListener('click', () => { save('meais-analytics-choice','declined'); banner.remove(); });
    const privacy = document.createElement('a'); privacy.href = '/privacy/'; privacy.textContent = 'Privacy information';
    banner.append(message,accept,decline,privacy); document.body.appendChild(banner);
  }
  document.addEventListener('click', event => {
    const link = event.target.closest?.('a');
    if (!link) return;
    if (link.matches('[data-hero-cta]')) track('hero_cta_click', {location:'hero'});
    if (link.getAttribute('href')?.startsWith('mailto:')) track('contact_email_click', {location:'contact'});
  });
  document.addEventListener('play', event => { if (event.target.tagName === 'VIDEO') track('film_play'); }, true);
  document.querySelector('[data-reset-measurement]')?.addEventListener('click', () => {
    try {
      localStorage.removeItem('meais-analytics-choice');
      localStorage.removeItem('meais-ab-homepage-cta-v1');
      document.cookie.split(';').forEach(part => {
        const name = part.split('=')[0].trim();
        if (name.startsWith('_ga')) {
          const labels = window.location.hostname.split('.');
          document.cookie = name + '=; Max-Age=0; path=/';
          for (let i=0; i<labels.length-1; i++) document.cookie = name + '=; Max-Age=0; path=/; domain=.' + labels.slice(i).join('.');
        }
      });
    } catch {}
    window.location.reload();
  });
  fetch('/assets/measurement-config.json', {cache:'no-store'})
    .then(response => response.ok ? response.json() : null)
    .then(config => {
      if (!config || !supported(config)) return;
      const choice = read('meais-analytics-choice');
      if (choice === 'accepted') load(config);
      else if (choice !== 'declined') consentUI(config);
    }).catch(() => { /* Measurement failure must not interrupt the website. */ });
})();
