import re

with open("templates/logs.html", "r") as f:
    c = f.read()

# Replace the button with one that has data attributes
old_btn = r'<button class="btn btn-sm btn-outline-primary px-2" onclick="viewLogDetails\(\{\{ log\.log_id \}\}\)" title="View Details"><i class="bi bi-eye"></i></button>'
new_btn = """<button class="btn btn-sm btn-outline-primary px-2" title="View Details" 
    data-bs-toggle="modal" data-bs-target="#viewLogModal" 
    data-id="{{ log.log_id }}" 
    data-ts="{{ log.timestamp }}" 
    data-sev="{{ log.severity }}" 
    data-host="{{ log.hostname or 'Unknown' }}" 
    data-type="{{ log.event_type }}" 
    data-sip="{{ log.source_ip }}" 
    data-dip="{{ log.dest_ip }}" 
    data-proto="{{ log.protocol }}" 
    data-msg="{{ log.message }}" 
    data-action="{{ log.action }}" 
    onclick="viewLogDetails(this)">
    <i class="bi bi-eye"></i>
</button>"""
c = re.sub(old_btn, new_btn, c)

modal_html = """
<!-- View Log Modal -->
<div class="modal fade" id="viewLogModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-lg">
        <div class="modal-content glass-modal">
            <div class="modal-header border-secondary">
                <h5 class="modal-title">Log Details <span id="logModalId" class="text-muted fs-6 ms-2"></span></h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <div class="modal-body">
                <div class="row g-3 mb-3">
                    <div class="col-md-6">
                        <label class="text-muted small">Timestamp</label>
                        <div id="logModalTs" class="fw-medium"></div>
                    </div>
                    <div class="col-md-6">
                        <label class="text-muted small">Severity</label>
                        <div><span id="logModalSev" class="badge"></span></div>
                    </div>
                    <div class="col-md-6">
                        <label class="text-muted small">Device Hostname</label>
                        <div id="logModalHost" class="fw-medium"></div>
                    </div>
                    <div class="col-md-6">
                        <label class="text-muted small">Event Type & Action</label>
                        <div class="fw-medium"><span id="logModalType"></span> / <span id="logModalAction" class="text-primary"></span></div>
                    </div>
                </div>
                
                <h6 class="border-bottom border-secondary pb-2 mt-4 mb-3">Network Info</h6>
                <div class="row g-3 mb-3">
                    <div class="col-md-4">
                        <label class="text-muted small">Source IP</label>
                        <div id="logModalSip" class="fw-medium text-info"></div>
                    </div>
                    <div class="col-md-4">
                        <label class="text-muted small">Destination IP</label>
                        <div id="logModalDip" class="fw-medium text-warning"></div>
                    </div>
                    <div class="col-md-4">
                        <label class="text-muted small">Protocol</label>
                        <div id="logModalProto" class="fw-medium"></div>
                    </div>
                </div>
                
                <h6 class="border-bottom border-secondary pb-2 mt-4 mb-3">Message payload</h6>
                <div class="bg-dark text-light p-3 rounded" style="font-family: monospace; font-size: 0.9em; word-break: break-all;">
                    <span id="logModalMsg"></span>
                </div>
            </div>
            <div class="modal-footer border-secondary">
                <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
            </div>
        </div>
    </div>
</div>
"""

# Replace the old JS function and append the modal
c = re.sub(r"function viewLogDetails\(id\) \{[\s\S]*?\}", """function viewLogDetails(btn) {
    document.getElementById('logModalId').innerText = '#' + btn.getAttribute('data-id');
    document.getElementById('logModalTs').innerText = btn.getAttribute('data-ts');
    
    let sev = btn.getAttribute('data-sev');
    let sevBadge = document.getElementById('logModalSev');
    sevBadge.innerText = sev;
    sevBadge.className = 'badge badge-severity-' + (sev ? sev.toLowerCase() : 'info');
    
    document.getElementById('logModalHost').innerText = btn.getAttribute('data-host');
    document.getElementById('logModalType').innerText = btn.getAttribute('data-type');
    document.getElementById('logModalAction').innerText = btn.getAttribute('data-action');
    document.getElementById('logModalSip').innerText = btn.getAttribute('data-sip');
    document.getElementById('logModalDip').innerText = btn.getAttribute('data-dip');
    document.getElementById('logModalProto').innerText = btn.getAttribute('data-proto');
    document.getElementById('logModalMsg').innerText = btn.getAttribute('data-msg');
}""", c)

# Insert modal HTML just before the last {% endblock %}
parts = c.rsplit("{% endblock %}", 1)
if len(parts) == 2:
    c = parts[0] + modal_html + "\n{% endblock %}" + parts[1]

with open("templates/logs.html", "w") as f:
    f.write(c)

print("Log details modal patched.")
