function fetchTime() {
  fetch('/api/time')
    .then(res => res.json())
    .then(data => {
      document.getElementById('timeBadge').textContent = data.time;
    });
}

setInterval(fetchTime, 1000);
fetchTime();