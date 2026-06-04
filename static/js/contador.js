document.addEventListener("DOMContentLoaded", function() {
    const contadorElemento = document.getElementById('contador-clientes');

    if (!contadorElemento) return;

    const animarContador = (elemento) => {
        const valorFinal = parseInt(elemento.getAttribute('data-valor-final'), 10);
        const duracion = 2000; // 2 segundos
        let inicio = null;

        const step = (timestamp) => {
            if (!inicio) inicio = timestamp;
            const progreso = Math.min((timestamp - inicio) / duracion, 1);
            elemento.textContent = Math.floor(progreso * valorFinal);

            if (progreso < 1) {
                window.requestAnimationFrame(step);
            }
        };

        window.requestAnimationFrame(step);
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animarContador(contadorElemento);
                observer.unobserve(entry.target); // Animar solo una vez
            }
        });
    }, { threshold: 0.5 });

    observer.observe(contadorElemento);
});