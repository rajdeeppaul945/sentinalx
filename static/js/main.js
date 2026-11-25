// Global Chart.js Settings for Light Theme
if (typeof Chart !== 'undefined') {
    Chart.defaults.color = '#475569'; // Slate 600
    Chart.defaults.font.family = "'Inter', sans-serif";
    Chart.defaults.plugins.tooltip.backgroundColor = 'rgba(15, 23, 42, 0.9)'; // Navy background for tooltips
    Chart.defaults.plugins.tooltip.titleColor = '#ffffff';
    Chart.defaults.plugins.tooltip.bodyColor = '#ffffff';
    Chart.defaults.plugins.tooltip.borderColor = 'rgba(255,255,255,0.1)';
    Chart.defaults.plugins.tooltip.borderWidth = 1;
    Chart.defaults.plugins.tooltip.padding = 10;
    Chart.defaults.plugins.tooltip.cornerRadius = 6;
    
    // Scale defaults
    Chart.defaults.scale.grid.color = '#e2e8f0'; // Slate 200
    Chart.defaults.scale.grid.borderColor = '#e2e8f0';
    Chart.defaults.scale.ticks.color = '#64748b'; // Slate 500
}

// Light Theme Colors mapped
const themeColors = {
    primary: '#3b82f6',
    success: '#22c55e',
    warning: '#f59e0b',
    danger: '#ef4444',
    critical: '#8b5cf6',
    info: '#3b82f6',
    primaryLight: 'rgba(59, 130, 246, 0.2)'
};

// Document Ready
document.addEventListener('DOMContentLoaded', function() {
    
    // Auto-dismiss Flash Messages
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Sidebar Toggle
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar');
    
    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function() {
            sidebar.classList.toggle('show');
        });
    }

    // Modal Form Reset
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        modal.addEventListener('hidden.bs.modal', function () {
            const form = this.querySelector('form');
            if (form) {
                form.reset();
            }
        });
    });

    // Table Sorting
    const sortableHeaders = document.querySelectorAll('th.sortable');
    sortableHeaders.forEach(header => {
        header.addEventListener('click', () => {
            const table = header.closest('table');
            const index = Array.from(header.parentNode.children).indexOf(header);
            const isAsc = header.classList.contains('asc');
            
            // Reset all headers
            sortableHeaders.forEach(h => {
                h.classList.remove('asc', 'desc');
            });
            
            // Set current header
            header.classList.add(isAsc ? 'desc' : 'asc');
            
            // Sort rows
            const rows = Array.from(table.querySelectorAll('tbody tr'));
            rows.sort((a, b) => {
                const aVal = a.children[index].textContent.trim();
                const bVal = b.children[index].textContent.trim();
                
                if (isAsc) {
                    return aVal.localeCompare(bVal, undefined, {numeric: true});
                } else {
                    return bVal.localeCompare(aVal, undefined, {numeric: true});
                }
            });
            
            const tbody = table.querySelector('tbody');
            tbody.innerHTML = '';
            rows.forEach(row => tbody.appendChild(row));
        });
    });

    // KPI Animation
    const kpiValues = document.querySelectorAll('.kpi-value');
    kpiValues.forEach(kpi => {
        const target = parseInt(kpi.getAttribute('data-target') || kpi.innerText.replace(/,/g, ''), 10);
        if (isNaN(target)) return;
        
        let current = 0;
        const increment = target / 50; // 50 steps
        const updateCounter = () => {
            if (current < target) {
                current += increment;
                kpi.innerText = Math.ceil(current).toLocaleString();
                setTimeout(updateCounter, 20);
            } else {
                kpi.innerText = target.toLocaleString();
            }
        };
        updateCounter();
    });

});

// Common API Handlers
window.API = {
    runDetection: async function(btnElement) {
        if(btnElement) {
            btnElement.disabled = true;
            btnElement.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Running...';
        }
        try {
            // Simulated API call
            await new Promise(resolve => setTimeout(resolve, 1500));
            showToast('Detection rules executed successfully', 'success');
        } catch (error) {
            showToast('Error running detection rules', 'danger');
        } finally {
            if(btnElement) {
                btnElement.disabled = false;
                btnElement.innerHTML = '<i class="bi bi-play-circle me-1"></i> Run Detection';
            }
        }
    },
    
    printReport: function() {
        window.print();
    }
};

// Toast Notification System
function showToast(message, type = 'info') {
    let toastContainer = document.getElementById('toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.id = 'toast-container';
        toastContainer.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        toastContainer.style.zIndex = '1055';
        document.body.appendChild(toastContainer);
    }

    const toastId = 'toast-' + Math.random().toString(36).substr(2, 9);
    
    // Icon based on type
    let icon = 'bi-info-circle';
    if (type === 'success') icon = 'bi-check-circle';
    if (type === 'danger') icon = 'bi-x-circle';
    if (type === 'warning') icon = 'bi-exclamation-triangle';

    const bgClass = `bg-${type}`;
    const textClass = type === 'warning' || type === 'info' ? 'text-dark' : 'text-white';

    const toastHTML = `
        <div id="${toastId}" class="toast align-items-center ${textClass} ${bgClass} border-0 mb-2 shadow" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body d-flex align-items-center gap-2">
                    <i class="bi ${icon} fs-5"></i>
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;

    toastContainer.insertAdjacentHTML('beforeend', toastHTML);
    const toastElement = document.getElementById(toastId);
    const bsToast = new bootstrap.Toast(toastElement, { delay: 4000 });
    bsToast.show();
    
    toastElement.addEventListener('hidden.bs.modal', function () {
        toastElement.remove();
    });
}
