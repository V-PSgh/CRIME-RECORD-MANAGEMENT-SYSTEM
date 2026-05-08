import re

filepath = r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\dashboard.js"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Change the View button in loadRecentFIRs back to viewFIR:
content = content.replace("onclick=\"dashboard.switchModule('fir')\">View</button>", "onclick=\"dashboard.viewFIR(${fir.fir_id})\">View</button>")

# 2. Also change the View button in the FIR Management table if it exists? Wait, the FIR table uses "Edit" and "Delete".
# Wait! In FIR Management:
# `<td>
#    <button class="btn-primary btn-sm" onclick="dashboard.editRecord('${moduleName}', ${item.fir_id})">Edit</button>
#    <button class="btn-danger btn-sm" onclick="dashboard.deleteRecord('${moduleName}', ${item.fir_id})">Delete</button>
# </td>`
# Let's also add a View button to the FIR module so they can use it there too!
fir_actions = """<button class="btn-primary btn-sm" onclick="dashboard.editRecord('${moduleName}', ${item.fir_id})">Edit</button>"""
view_action = """<button class="btn-secondary btn-sm" onclick="dashboard.viewFIR(${item.fir_id})">View</button>\n                            <button class="btn-primary btn-sm" onclick="dashboard.editRecord('${moduleName}', ${item.fir_id})">Edit</button>"""
content = content.replace(fir_actions, view_action)

# 3. Inject the viewFIR function right before loadModuleData:

view_func = """
    async viewFIR(id) {
        try {
            const token = localStorage.getItem('auth_token');
            const basePath = window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname;
            const response = await fetch(`${basePath}:5000/api/fir/list`, {
                headers: { 'Authorization': `Bearer ${token}` }
            });
            if (response.ok) {
                const data = await response.json();
                const fir = data.find(f => f.fir_id === id);
                if (fir) {
                    const html = `
                        <h3 style="margin-bottom:15px; border-bottom: 2px solid #ccc; padding-bottom:5px; color: var(--primary-color);">FIR Details (#${fir.fir_number})</h3>
                        <p style="margin-bottom:8px;"><strong>Date:</strong> ${fir.fir_date}</p>
                        <p style="margin-bottom:8px;"><strong>Crime Type:</strong> ${fir.crime_type}</p>
                        <p style="margin-bottom:8px;"><strong>Location:</strong> ${fir.location}</p>
                        <p style="margin-bottom:8px;"><strong>Status:</strong> <span class="badge ${fir.status === 'Filed' ? 'bg-primary' : fir.status === 'Closed' ? 'bg-success' : 'bg-warning'}" style="padding: 3px 8px; border-radius: 12px; font-weight: bold; background: #e0e0e0; color: #333;">${fir.status}</span></p>
                        <p style="margin-bottom:8px;"><strong>Assigned Officer:</strong> ${fir.officer_name}</p>
                        <hr style="margin: 15px 0; border: 0; border-top: 1px solid #ccc;">
                        <p style="background: #f8f9fa; padding: 15px; border-radius: 6px; border-left: 4px solid var(--primary-color);">
                            <strong>Description:</strong><br><br>
                            ${fir.description || 'No detailed description available.'}
                        </p>
                    `;
                    document.getElementById('viewContainer').innerHTML = html;
                    document.getElementById('viewModal').style.display = 'flex';
                }
            }
        } catch (e) {
            console.error('Error fetching FIR details for view:', e);
            alert('Failed to load FIR details');
        }
    }

    async loadModuleData(moduleName) {"""

content = content.replace("    async loadModuleData(moduleName) {", view_func)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Patch installed")
