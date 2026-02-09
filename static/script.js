function startTimer(seconds) {
    let t = seconds;
    const el = document.getElementById("time");

    setInterval(() => {
        const h = Math.floor(t / 3600);
        const m = Math.floor((t % 3600) / 60);
        const s = t % 60;

        el.textContent =
            String(h).padStart(2, "0") + ":" +
            String(m).padStart(2, "0") + ":" +
            String(s).padStart(2, "0");

        t--;
        if (t < 0) t = seconds;
    }, 1000);
}

startTimer(5 * 60 * 60);
