import re
with open("templates/base.html", "r") as f:
    c = f.read()

old_bell = """                <div class="position-relative">
                    <i class="bi bi-bell fs-5 text-secondary cursor-pointer"></i>
                    <span class="position-absolute top-0 start-100 translate-middle p-1 bg-danger border border-light rounded-circle"></span>
                </div>"""

new_bell = """                <div class="position-relative dropdown">
                    <div class="cursor-pointer" data-bs-toggle="dropdown" aria-expanded="false" id="notificationDropdown">
                        <i class="bi bi-bell fs-5 text-secondary"></i>
                        <span id="notif-badge" class="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger" style="font-size: 0.6rem; display: none;">
                            0
                        </span>
                    </div>
                    <ul class="dropdown-menu dropdown-menu-end shadow" aria-labelledby="notificationDropdown" style="width: 320px; max-height: 400px; overflow-y: auto;" id="notif-list">
                        <li><h6 class="dropdown-header">Notifications</h6></li>
                        <li id="notif-empty"><a class="dropdown-item text-muted text-center py-3" href="#">No new notifications</a></li>
                        <li><hr class="dropdown-divider"></li>
                        <li><a class="dropdown-item text-center text-primary" href="/alerts">View All Alerts</a></li>
                    </ul>
                </div>"""

c = c.replace(old_bell, new_bell)

script_block = """
<script>
function fetchNotifications() {
    fetch('/api/notifications')
    .then(response => response.json())
    .then(data => {
        const badge = document.getElementById('notif-badge');
        const list = document.getElementById('notif-list');
        const empty = document.getElementById('notif-empty');
        
        // Remove existing items (except header, empty state, and footer)
        const items = list.querySelectorAll('.notif-item');
        items.forEach(i => i.remove());
        
        if (data.length > 0) {
            badge.style.display = 'inline-block';
            badge.innerText = data.length;
            empty.style.display = 'none';
            
            // Insert after header
            let insertBeforeNode = empty.nextElementSibling;
            
            data.forEach(alert => {
                let li = document.createElement('li');
                li.className = 'notif-item';
                
                let color = 'primary';
                if(alert.severity == 'Critical') color = 'danger';
                if(alert.severity == 'High') color = 'warning';
                
                li.innerHTML = `
                    <a class="dropdown-item border-bottom py-2" href="/alerts">
                        <div class="d-flex align-items-center">
                            <span class="badge bg-${color} me-2">${alert.severity}</span>
                            <span class="small text-truncate" style="max-width: 200px;">${alert.title}</span>
                        </div>
                        <div class="small text-muted mt-1 text-end">${alert.created_at}</div>
                    </a>
                `;
                list.insertBefore(li, insertBeforeNode);
            });
        } else {
            badge.style.display = 'none';
            empty.style.display = 'block';
        }
    })
    .catch(e => console.error(e));
}

document.addEventListener('DOMContentLoaded', () => {
    fetchNotifications();
    setInterval(fetchNotifications, 10000); // Check every 10 seconds
});
</script>
</body>
"""

c = c.replace("</body>", script_block)

with open("templates/base.html", "w") as f:
    f.write(c)

print("Base layout patched with notifications")
