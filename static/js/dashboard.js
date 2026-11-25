document.addEventListener("DOMContentLoaded", function() {
    
    // Initialize Charts
    const ctxLogs = document.getElementById('logsSeverityChart');
    let logsChart;
    if (ctxLogs) {
        logsChart = new Chart(ctxLogs, {
            type: 'doughnut',
            data: {
                labels: ['Critical', 'High', 'Medium', 'Low'],
                datasets: [{
                    data: [
                        chartData.logsSeverity['Critical'] || 0, 
                        chartData.logsSeverity['High'] || 0, 
                        chartData.logsSeverity['Medium'] || 0, 
                        chartData.logsSeverity['Low'] || 0
                    ],
                    backgroundColor: ['#dc3545', '#ffc107', '#0dcaf0', '#198754']
                }]
            },
            options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: 'right' } } }
        });
    }

    const ctxIps = document.getElementById('topIpsChart');
    let ipsChart;
    if (ctxIps) {
        const ipLabels = chartData.topIps.map(i => i.ip);
        const ipCounts = chartData.topIps.map(i => i.count);
        ipsChart = new Chart(ctxIps, {
            type: 'bar',
            data: {
                labels: ipLabels,
                datasets: [{
                    label: 'Event Count',
                    data: ipCounts,
                    backgroundColor: '#3457D5'
                }]
            },
            options: { responsive: true, maintainAspectRatio: false, scales: { y: { beginAtZero: true } } }
        });
    }

    // Toggle Generator
    const generatorToggle = document.getElementById('logGeneratorToggle');
    const generatorInterval = document.getElementById('generatorInterval');
    const generatorLabel = document.getElementById('logGeneratorLabel');

    if (generatorToggle) {
        const updateGenerator = function() {
            const isEnabled = generatorToggle.checked;
            const interval = generatorInterval.value;
            
            if(isEnabled) {
                generatorLabel.innerHTML = '<span class="badge bg-success">Running</span>';
            } else {
                generatorLabel.innerHTML = '<span class="badge bg-secondary">Stopped</span>';
            }

            fetch('/dashboard/settings/generator', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ enabled: isEnabled, interval: interval })
            });
        };

        generatorToggle.addEventListener('change', updateGenerator);
        generatorInterval.addEventListener('change', updateGenerator);
    }

    // Real-time Dashboard Update (Auto Refresh)
    setInterval(() => {
        fetch('/dashboard/api/stats')
            .then(response => response.json())
            .then(data => {
                document.getElementById('stat-total-logs').innerText = data.total_logs;
                document.getElementById('stat-active-alerts').innerText = data.active_alerts;
                document.getElementById('stat-open-incidents').innerText = data.open_incidents;
                
                document.getElementById('stat-critical-logs').innerText = data.critical_logs;
                document.getElementById('stat-high-logs').innerText = data.high_logs;
                document.getElementById('stat-medium-logs').innerText = data.medium_logs;
                document.getElementById('stat-low-logs').innerText = data.low_logs;

                // Update charts data simply by refreshing page for now, or just let them be
                // For a full implementation, update chart.data.datasets[0].data and chart.update()
            })
            .catch(err => console.error("Error fetching stats:", err));
    }, 5000); // 5 seconds

});
