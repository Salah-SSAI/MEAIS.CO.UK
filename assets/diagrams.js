/* Bespoke diagrams enhance static, readable SVG and mobile stage lists. */
(() => {
  const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)');
  const roots = document.querySelectorAll('.bespoke-diagram, .method-visual');
  const observer = typeof IntersectionObserver === 'function' ? new IntersectionObserver(entries => {
    entries.forEach(entry => entry.target.classList.toggle('is-inview', entry.isIntersecting));
  }, { threshold: 0.12 }) : null;

  roots.forEach(root => {
    const pause = root.querySelector('.diagram-pause');
    const setPaused = value => {
      root.dataset.paused = String(value);
      if (pause) {
        pause.disabled = Boolean(reduce?.matches);
        pause.textContent = reduce?.matches ? 'Reduced motion' : value ? 'Play motion' : 'Pause motion';
        pause.setAttribute('aria-pressed', String(value));
      }
    };
    setPaused(Boolean(reduce?.matches));
    pause?.addEventListener('click', () => setPaused(root.dataset.paused !== 'true'));
    reduce?.addEventListener?.('change', event => setPaused(event.matches));
    if (observer) observer.observe(root); else root.classList.add('is-inview');

    const storyNode = root.querySelector('.diagram-story');
    if (!storyNode) return;
    const story = JSON.parse(storyNode.textContent);
    const buttons = root.querySelectorAll('[data-diagram-select]');
    const caption = root.querySelector('.diagram-caption');
    buttons.forEach(button => button.addEventListener('click', () => {
      const index = Number(button.dataset.diagramSelect);
      const step = story.steps[index];
      if (!step) return;
      root.dataset.stage = String(index);
      buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      caption.setAttribute('aria-live', 'polite');
      caption.querySelector('[data-diagram-label]').textContent = step[0];
      caption.querySelector('[data-diagram-title]').textContent = step[1];
      caption.querySelector('[data-diagram-copy]').textContent = step[2];
    }));
  });
  document.addEventListener('visibilitychange', () => {
    roots.forEach(root => root.classList.toggle('document-hidden', document.hidden));
  });
})();
