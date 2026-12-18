/* Progressive enhancement. All core content and links are server-rendered. */
(() => {
  const workflowData = document.getElementById('workflow-data');
  if (workflowData) {
    const workflows = JSON.parse(workflowData.textContent);
    const panel = document.getElementById('workflow-panel');
    document.querySelectorAll('[data-workflow]').forEach(button => {
      button.addEventListener('click', () => {
        const item = workflows.find(w => w.slug === button.dataset.workflow);
        if (!item) return;
        document.querySelectorAll('[data-workflow]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
        panel.querySelector('[data-name]').textContent = item.name;
        panel.querySelector('[data-problem]').textContent = item.problem;
        panel.querySelector('[data-summary]').textContent = item.summary;
        panel.querySelector('[data-request]').textContent = item.request;
        panel.querySelector('[data-evidence]').textContent = item.sources.join(' · ');
        panel.querySelector('[data-draft]').textContent = item.draft;
        panel.querySelector('[data-approval]').textContent = item.approval;
        panel.querySelector('[data-detail]').href = '/solutions/' + item.slug + '/';
      });
    });
  }
  const methodData = document.getElementById('method-data');
  if (methodData) {
    const methods = JSON.parse(methodData.textContent);
    const panel = document.getElementById('method-panel');
    document.querySelectorAll('[data-method]').forEach(button => {
      button.addEventListener('click', () => {
        const item = methods[Number(button.dataset.method)];
        document.querySelectorAll('[data-method]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
        panel.querySelector('[data-method-title]').textContent = item.name;
        panel.querySelector('[data-method-description]').textContent = item.description;
        panel.querySelector('[data-method-output]').textContent = item.output;
        panel.querySelector('[data-method-gate]').textContent = item.gate;
        document.querySelectorAll('[data-diagram-step]').forEach((node, index) => {
          node.setAttribute('fill', index === Number(button.dataset.method) ? '#58e6c5' : '#e2ebef');
        });
      });
    });
  }
  const form = document.getElementById('enquiry-form');
  if (form) {
    if (window.location?.search?.includes('service=open-source-ai')) {
      const interest = document.getElementById('interest');
      if (interest) interest.value = 'Open-source AI setup and support';
    }
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const body = [
        'Hello MEAIS,', '',
        'The workflow I want to improve:', String(data.get('workflow')).trim(), '',
        'Systems or information involved:', String(data.get('systems')).trim() || 'To discuss', '',
        'What a useful change would look like:', String(data.get('outcome')).trim(), '',
        'Starting point: ' + data.get('interest'), '',
        'From: ' + String(data.get('name')).trim()
      ].join('\n');
      const output = document.getElementById('email-output');
      output.hidden = false;
      document.getElementById('email-draft').value = body;
      document.getElementById('email-link').href = 'mailto:salah@meais.co.uk?subject=' + encodeURIComponent('AI workflow enquiry: ' + data.get('interest')) + '&body=' + encodeURIComponent(body);
      output.focus();
      document.getElementById('enquiry-status').textContent = 'Your email draft is ready below. Nothing has been sent.';
      window.meaisTrack?.('email_draft_prepared');
    });
    document.getElementById('copy-email').addEventListener('click', async () => {
      const draft = document.getElementById('email-draft');
      try {
        await navigator.clipboard.writeText(draft.value);
        document.getElementById('enquiry-status').textContent = 'Email draft copied. Paste it into your email app and send it to salah@meais.co.uk.';
      } catch {
        draft.focus(); draft.select();
        document.getElementById('enquiry-status').textContent = 'Select and copy the email draft below, then send it to salah@meais.co.uk.';
      }
    });
  }
})();
