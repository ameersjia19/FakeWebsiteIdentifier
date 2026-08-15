document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (form) {
        form.addEventListener("submit", function (e) {
            e.preventDefault();

            setTimeout(() => {
                form.submit();
            }, 300);
        });
    }

    const scoreElement = document.getElementById("scoreValue");

    if (scoreElement) {
        const score = parseInt(scoreElement.dataset.score) || 0;
        animateTrustScore(score);
    }

});

function animateTrustScore(score) {

    const circle = document.querySelector(".progress");
    const scoreText = document.getElementById("scoreValue");

    if (!circle || !scoreText) return;

    const radius = 70;
    const circumference = 2 * Math.PI * radius;

    circle.style.strokeDasharray = circumference;
    circle.style.strokeDashoffset = circumference;

    const offset = circumference - (score / 100) * circumference;

    if (score >= 80) {
        circle.style.stroke = "#22c55e";
    } else if (score >= 50) {
        circle.style.stroke = "#f59e0b";
    } else {
        circle.style.stroke = "#ef4444";
    }

    let current = 0;

    const counter = setInterval(() => {

        scoreText.innerText = current;

        circle.style.strokeDashoffset =
            circumference - (current / 100) * circumference;

        if (current >= score) {
            clearInterval(counter);
            scoreText.innerText = score;
        }

        current++;

    }, 15);

}