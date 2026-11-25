import re
import os

modals = {
    "users.html": """
<!-- Edit User Modal -->
<div class="modal fade" id="editUserModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content glass-modal">
            <div class="modal-header border-secondary">
                <h5 class="modal-title">Edit User</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <form id="editUserForm" method="POST">
                <div class="modal-body">
                    <div class="mb-3">
                        <label class="form-label">New Password (leave blank to keep current)</label>
                        <input type="password" class="form-control" name="password">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Role</label>
                        <select class="form-select" name="role_id" id="editUserRole" required>
                            {% for role in roles %}
                            <option value="{{ role.role_id }}">{{ role.role_name }}</option>
                            {% endfor %}
                        </select>
                    </div>
                </div>
                <div class="modal-footer border-secondary">
                    <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
                    <button type="submit" class="btn btn-primary">Save Changes</button>
                </div>
            </form>
        </div>
    </div>
</div>
<script>
function editUser(btn) {
    const id = btn.getAttribute('data-id');
    const roleId = btn.getAttribute('data-role');
    document.getElementById('editUserForm').action = '/users/edit/' + id;
    document.getElementById('editUserRole').value = roleId;
}
</script>
""",
    "devices.html": """
<!-- Edit Device Modal -->
<div class="modal fade" id="editDeviceModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content glass-modal">
            <div class="modal-header border-secondary">
                <h5 class="modal-title">Edit Device</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <form id="editDeviceForm" method="POST">
                <div class="modal-body">
                    <div class="mb-3">
                        <label class="form-label">Hostname</label>
                        <input type="text" class="form-control" name="hostname" id="editDeviceHostname" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">IP Address</label>
                        <input type="text" class="form-control" name="ip_address" id="editDeviceIp" required>
                    </div>
                </div>
                <div class="modal-footer border-secondary">
                    <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
                    <button type="submit" class="btn btn-primary">Save Changes</button>
                </div>
            </form>
        </div>
    </div>
</div>
<script>
function editDevice(btn) {
    const id = btn.getAttribute('data-id');
    const hostname = btn.getAttribute('data-hostname');
    const ip = btn.getAttribute('data-ip');
    document.getElementById('editDeviceForm').action = '/devices/edit/' + id;
    document.getElementById('editDeviceHostname').value = hostname;
    document.getElementById('editDeviceIp').value = ip;
}
</script>
""",
    "rules.html": """
<!-- Edit Rule Modal -->
<div class="modal fade" id="editRuleModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content glass-modal">
            <div class="modal-header border-secondary">
                <h5 class="modal-title">Edit Detection Rule</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <form id="editRuleForm" method="POST">
                <div class="modal-body">
                    <div class="mb-3">
                        <label class="form-label">Rule Name</label>
                        <input type="text" class="form-control" name="rule_name" id="editRuleName" required>
                    </div>
                </div>
                <div class="modal-footer border-secondary">
                    <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
                    <button type="submit" class="btn btn-primary">Save Changes</button>
                </div>
            </form>
        </div>
    </div>
</div>
<script>
function editRule(btn) {
    const id = btn.getAttribute('data-id');
    const name = btn.getAttribute('data-name');
    document.getElementById('editRuleForm').action = '/rules/edit/' + id;
    document.getElementById('editRuleName').value = name;
}
</script>
""",
    "alerts.html": """
<!-- Edit Alert Modal -->
<div class="modal fade" id="editAlertModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content glass-modal">
            <div class="modal-header border-secondary">
                <h5 class="modal-title">Update Alert Status</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <form id="editAlertForm" method="POST">
                <div class="modal-body">
                    <div class="mb-3">
                        <label class="form-label">Status</label>
                        <select class="form-select" name="status" id="editAlertStatus" required>
                            <option value="Open">Open</option>
                            <option value="Investigating">Investigating</option>
                            <option value="Resolved">Resolved</option>
                            <option value="False Positive">False Positive</option>
                        </select>
                    </div>
                </div>
                <div class="modal-footer border-secondary">
                    <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
                    <button type="submit" class="btn btn-primary">Update Alert</button>
                </div>
            </form>
        </div>
    </div>
</div>
<script>
function editAlert(btn) {
    const id = btn.getAttribute('data-id');
    const status = btn.getAttribute('data-status');
    document.getElementById('editAlertForm').action = '/alerts/edit/' + id;
    document.getElementById('editAlertStatus').value = status;
}
</script>
""",
    "incidents.html": """
<!-- Edit Incident Modal -->
<div class="modal fade" id="editIncidentModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content glass-modal">
            <div class="modal-header border-secondary">
                <h5 class="modal-title">Update Incident Status</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <form id="editIncidentForm" method="POST">
                <div class="modal-body">
                    <div class="mb-3">
                        <label class="form-label">Status</label>
                        <select class="form-select" name="status" id="editIncidentStatus" required>
                            <option value="Open">Open</option>
                            <option value="Investigating">Investigating</option>
                            <option value="Contained">Contained</option>
                            <option value="Eradicated">Eradicated</option>
                            <option value="Recovered">Recovered</option>
                            <option value="Closed">Closed</option>
                        </select>
                    </div>
                </div>
                <div class="modal-footer border-secondary">
                    <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Cancel</button>
                    <button type="submit" class="btn btn-primary">Update Incident</button>
                </div>
            </form>
        </div>
    </div>
</div>
<script>
function editIncident(btn) {
    const id = btn.getAttribute('data-id');
    const status = btn.getAttribute('data-status');
    document.getElementById('editIncidentForm').action = '/incidents/edit/' + id;
    document.getElementById('editIncidentStatus').value = status;
}
</script>
"""
}

for file, modal_html in modals.items():
    path = os.path.join("templates", file)
    with open(path, "r") as f:
        content = f.read()
    
    # We will inject the modal_html just before the last {% endblock %}
    # We can split by {% endblock %}, join all but last, append modal, then last {% endblock %}
    parts = content.rsplit("{% endblock %}", 1)
    if len(parts) == 2:
        new_content = parts[0] + modal_html + "\n{% endblock %}" + parts[1]
        with open(path, "w") as f:
            f.write(new_content)

print("Modals injected safely.")
