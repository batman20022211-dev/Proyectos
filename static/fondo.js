// Burbujitas de luz que suben por la pantalla
(function () {
    const total = window.innerWidth < 600 ? 14 : 28;
    for (let i = 0; i < total; i++) {
        const p = document.createElement('span');
        p.className = 'particula';
        const tam = 4 + Math.random() * 12;
        p.style.width = p.style.height = tam + 'px';
        p.style.left = Math.random() * 100 + 'vw';
        p.style.animationDuration = (9 + Math.random() * 14) + 's';
        p.style.animationDelay = (-Math.random() * 20) + 's';
        p.style.opacity = 0.4 + Math.random() * 0.6;
        document.body.appendChild(p);
    }
})();
