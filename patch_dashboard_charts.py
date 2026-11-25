with open("templates/dashboard.html", "r") as f:
    c = f.read()

chart_script = """
<script>
document.addEventListener("DOMContentLoaded", function() {
    // Severity Doughnut Chart
    const severityCtx = document.getElementById('severityDoughnutChart');
    if (severityCtx) {
        new Chart(severityCtx, {
            type: 'doughnut',
            data: {
                labels: {{ severity_chart.labels | tojson }},
                datasets: [{
                    data: {{ severity_chart.data | tojson }},
                    backgroundColor: ['#dc3545', '#fd7e14', '#ffc107', '#0dcaf0', '#6c757d'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { position: 'right', labels: { color: '#495057' } }
                }
            }
        });
    }

    // Log Activity Timeline
    const timelineCtx = document.getElementById('timelineChart');
    if (timelineCtx) {
        new Chart(timelineCtx, {
            type: 'line',
            data: {
                labels: {{ timeline_chart.labels | tojson }},
                datasets: [{
                    label: 'Logs Processed',
                    data: {{ timeline_chart.data | tojson }},
                    borderColor: '#0d6efd',
                    backgroundColor: 'rgba(13, 110, 253, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.3,
                    pointRadius: 3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { beginAtZero: true, grid: { color: '#e9ecef' } },
                    x: { grid: { display: false } }
                }
            }
        });
    }
});
</script>
"""

c = c.replace("{% block scripts %}", "{% block scripts %}\n" + chart_script)

with open("templates/dashboard.html", "w") as f:
    f.write(c)
