// Minimal JS: mobile menu toggle & active nav highlighting based on body data-page
document.addEventListener('DOMContentLoaded', () => {
    const current = document.body.dataset.page;
    document.querySelectorAll('[data-nav]').forEach(a => {
        if (a.dataset.nav === current) a.classList.add('active');
    });
});