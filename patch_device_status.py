with open("templates/devices.html", "r") as f:
    c = f.read()

# Add data-status to the Edit button
c = c.replace('data-ip="{{ device.ip_address }}" onclick="editDevice(this)"', 
              'data-ip="{{ device.ip_address }}" data-status="{{ device.status }}" onclick="editDevice(this)"')

# Add Status dropdown to Edit Device Modal
edit_modal_ip_field = """                    <div class="mb-3">
                        <label class="form-label">IP Address</label>
                        <input type="text" class="form-control" name="ip_address" id="editDeviceIp" required>
                    </div>"""

edit_modal_status_field = """                    <div class="mb-3">
                        <label class="form-label">Status</label>
                        <select class="form-select" name="status" id="editDeviceStatus" required>
                            <option value="Active">Active</option>
                            <option value="Inactive">Inactive</option>
                            <option value="Maintenance">Maintenance</option>
                        </select>
                    </div>"""

c = c.replace(edit_modal_ip_field, edit_modal_ip_field + "\n" + edit_modal_status_field)

# Add JS logic to select the status
js_logic = """    const ip = btn.getAttribute('data-ip');
    const status = btn.getAttribute('data-status');
    document.getElementById('editDeviceForm').action = '/devices/edit/' + id;
    document.getElementById('editDeviceHostname').value = hostname;
    document.getElementById('editDeviceIp').value = ip;
    document.getElementById('editDeviceStatus').value = status;"""

c = c.replace("""    const ip = btn.getAttribute('data-ip');
    document.getElementById('editDeviceForm').action = '/devices/edit/' + id;
    document.getElementById('editDeviceHostname').value = hostname;
    document.getElementById('editDeviceIp').value = ip;""", js_logic)

with open("templates/devices.html", "w") as f:
    f.write(c)

with open("routes/devices.py", "r") as f:
    c = f.read()

old_py = """def edit_device(device_id):
    hostname = request.form.get('hostname')
    ip = request.form.get('ip_address')
    
    db.execute_non_query("UPDATE Devices SET hostname = %s, ip_address = %s, updated_at = NOW() WHERE device_id = %s", (hostname, ip, device_id))"""

new_py = """def edit_device(device_id):
    hostname = request.form.get('hostname')
    ip = request.form.get('ip_address')
    status = request.form.get('status')
    
    db.execute_non_query("UPDATE Devices SET hostname = %s, ip_address = %s, status = %s, updated_at = NOW() WHERE device_id = %s", (hostname, ip, status, device_id))"""

c = c.replace(old_py, new_py)

with open("routes/devices.py", "w") as f:
    f.write(c)

print("Device status edit patched")
