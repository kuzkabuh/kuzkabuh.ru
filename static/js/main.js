document.addEventListener('htmx:afterSwap', (e) => {
  // небольшие UX-хуки
  if (e.detail.target && e.detail.target.id === 'lead-form-wrapper') {
    const el = document.getElementById('lead-form-wrapper');
    if (el) el.scrollIntoView({behavior:'smooth'});
  }
});
