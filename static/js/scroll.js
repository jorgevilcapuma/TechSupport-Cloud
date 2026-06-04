document.addEventListener("DOMContentLoaded", function() {
    const cards = document.querySelectorAll('.card-scroll');

    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    cards.forEach(card => {
        observer.observe(card);
    });
});

    tailwind.config = {
        theme: {
            extend: {
                colors: {
                    brandBlue: '#0c53d6',
                    brandBgLight: '#f8fafc',
                }
            }
        }
    }