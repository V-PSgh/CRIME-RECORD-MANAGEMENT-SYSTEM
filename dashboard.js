// Crime Record Management System - Dashboard Script

// Module Management
class Dashboard {
    constructor() {
        this.currentModule = 'dashboard';
        this.init();
    }
    
    init() {
        this.setupEventListeners();
        this.checkAuth();
        this.loadDashboardData();
        this.setupModalHandlers();
    }
    
    checkAuth() {
        const token = localStorage.getItem('auth_token');
        const officerName = localStorage.getItem('officer_name');
        
        if (!token) {
            window.location.href = 'login.html';
        }
        
        // Update user display
        if (officerName) {
            document.getElementById('userDisplay').textContent = officerName;
        }
    }
    
    setupEventListeners() {
        // Navigation links
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const module = link.getAttribute('data-module');
                
                if (module === 'logout') {
                    this.logout();
                } else {
                    this.switchModule(module);
                }
            });
        });
        
        // Add buttons
        document.getElementById('addFIRBtn')?.addEventListener('click', () => this.showAddForm('fir'));
        document.getElementById('addSuspectBtn')?.addEventListener('click', () => this.showAddForm('suspect'));
        document.getElementById('addVictimBtn')?.addEventListener('click', () => this.showAddForm('victim'));
        document.getElementById('addOfficerBtn')?.addEventListener('click', () => this.showAddForm('officer'));
        
        // Action buttons
        document.getElementById('runPredictionBtn')?.addEventListener('click', () => this.runPrediction());
        document.getElementById('viewPredictionReportBtn')?.addEventListener('click', () => this.viewPredictionReport());
        
        // Sidebar toggle
        document.querySelector('.toggle-sidebar')?.addEventListener('click', () => {
            document.querySelector('.sidebar-nav').classList.toggle('show');
        });
    }
    
    switchModule(moduleName) {
        // Hide all modules
        document.querySelectorAll('.module').forEach(m => m.classList.remove('active'));
        
        // Show selected module
        const module = document.getElementById(`${moduleName}-module`);
        if (module) {
            module.classList.add('active');
        }
        
        // Update nav links
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('data-module') === moduleName) {
                link.classList.add('active');
            }
        });
        
        // Update page title
        const titles = {
            'dashboard': 'Dashboard',
            'fir': 'FIR Management',
            'suspect': 'Suspect Management',
            'victim': 'Victim Management',
            'officer': 'Officer Management',
            'case-status': 'Case Status Tracking',
            'analytics': 'Crime Analytics',
            'prediction': 'AI Crime Prediction'
        };
        
        document.getElementById('pageTitle').textContent = titles[moduleName] || moduleName;
        
        // Load module data
        this.loadModuleData(moduleName);
        
        this.currentModule = moduleName;
    }
    
    async loadDashboardData() {
        try {
            const token = localStorage.getItem('auth_token');
            
            // Fetch dashboard statistics
            const response = await fetch(`${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/dashboard/stats`, {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            
            if (response.ok) {
                const data = await response.json();
                
                document.getElementById('totalFIRs').textContent = data.total_firs || 0;
                document.getElementById('activeCases').textContent = data.active_cases || 0;
                document.getElementById('totalSuspects').textContent = data.total_suspects || 0;
                document.getElementById('closedCases').textContent = data.closed_cases || 0;
                
                // Load recent FIRs
                this.loadRecentFIRs(data.recent_firs || []);
            }
        } catch (error) {
            console.error('Error loading dashboard data:', error);
        }
    }
    
    loadRecentFIRs(firs) {
        const tbody = document.getElementById('recentFIRsTable');
        
        if (firs.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6">No recent FIRs</td></tr>';
            return;
        }
        
        tbody.innerHTML = firs.map(fir => `
            <tr>
                <td>${fir.fir_number}</td>
                <td>${fir.fir_date}</td>
                <td>${fir.crime_type}</td>
                <td>${fir.location}</td>
                <td>${fir.status}</td>
                <td>
                    <button class="btn-primary" onclick="dashboard.viewFIR(${fir.fir_id})">View</button>
                </td>
            </tr>
        `).join('');
    }
    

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

    async loadModuleData(moduleName) {
        try {
            const token = localStorage.getItem('auth_token');
            
            let endpoint = '';
            let tableId = '';
            
            switch(moduleName) {
                case 'fir':
                    endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/fir/list`;
                    tableId = 'firTable';
                    break;
                case 'suspect':
                    endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/suspect/list`;
                    tableId = 'suspectTable';
                    break;
                case 'victim':
                    endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/victim/list`;
                    tableId = 'victimTable';
                    break;
                case 'officer':
                    endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/officer/list`;
                    tableId = 'officerTable';
                    break;
                case 'case-status':
                    endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/case-status/list`;
                    tableId = 'caseStatusTable';
                    break;
            }
            
            if (!endpoint) return;
            
            const response = await fetch(endpoint, {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            
            if (response.ok) {
                const data = await response.json();
                this.currentData = data;
                this.populateTable(tableId, data, moduleName);
            }
        } catch (error) {
            console.error(`Error loading ${moduleName} data:`, error);
        }
    }
    
    populateTable(tableId, data, moduleName) {
        const tbody = document.getElementById(tableId);
        
        if (!data || data.length === 0) {
            tbody.innerHTML = `<tr><td colspan="7">No records found</td></tr>`;
            return;
        }
        
        let html = '';
        
        switch(moduleName) {
            case 'fir':
                html = data.map(item => `
                    <tr>
                        <td>${item.fir_number}</td>
                        <td>${item.fir_date}</td>
                        <td>${item.crime_type}</td>
                        <td>${item.location}</td>
                        <td>${item.officer_name}</td>
                        <td><span class="badge badge-info">${item.status}</span></td>
                        <td>
                            <button class="btn-primary" onclick="dashboard.editRecord('fir', ${item.fir_id})">Edit</button>
                            <button class="btn-secondary" onclick="dashboard.deleteRecord('fir', ${item.fir_id})">Delete</button>
                        </td>
                    </tr>
                `).join('');
                break;
            case 'suspect':
                html = data.map(item => `
                    <tr>
                        <td>${item.suspect_id}</td>
                        <td>${item.first_name} ${item.last_name}</td>
                        <td>${item.date_of_birth}</td>
                        <td><span class="badge">${this.getRiskLevelBadge(item.risk_level)}</span></td>
                        <td><span class="badge">${this.getStatusBadge(item.status)}</span></td>
                        <td>${item.contact_number}</td>
                        <td>
                            <button class="btn-primary" onclick="dashboard.editRecord('suspect', ${item.suspect_id})">Edit</button>
                            <button class="btn-secondary" onclick="dashboard.deleteRecord('suspect', ${item.suspect_id})">Delete</button>
                        </td>
                    </tr>
                `).join('');
                break;
            case 'victim':
                html = data.map(item => `
                    <tr>
                        <td>${item.victim_id}</td>
                        <td>${item.first_name} ${item.last_name}</td>
                        <td>${item.date_of_birth}</td>
                        <td>${item.gender}</td>
                        <td>${item.contact_number}</td>
                        <td><span class="badge">${this.getStatusBadge(item.status)}</span></td>
                        <td>
                            <button class="btn-primary" onclick="dashboard.editRecord('victim', ${item.victim_id})">Edit</button>
                            <button class="btn-secondary" onclick="dashboard.deleteRecord('victim', ${item.victim_id})">Delete</button>
                        </td>
                    </tr>
                `).join('');
                break;
            case 'officer':
                html = data.map(item => `
                    <tr>
                        <td>${item.badge_number}</td>
                        <td>${item.officer_name}</td>
                        <td>${item.rank}</td>
                        <td>${item.role}</td>
                        <td>${item.station_name}</td>
                        <td><span class="badge">${this.getStatusBadge(item.status)}</span></td>
                        <td>
                            <button class="btn-primary" onclick="dashboard.editRecord('officer', ${item.officer_id})">Edit</button>
                            <button class="btn-secondary" onclick="dashboard.deleteRecord('officer', ${item.officer_id})">Delete</button>
                        </td>
                    </tr>
                `).join('');
                break;
            case 'case-status':
                html = data.map(item => `
                    <tr>
                        <td>${item.fir_number}</td>
                        <td>${item.crime_type}</td>
                        <td><span class="badge">${item.status}</span></td>
                        <td>${item.status_date}</td>
                        <td>${item.updated_by}</td>
                        <td>
                            <button class="btn-primary" onclick="dashboard.updateCaseStatus(${item.fir_id})">Update</button>
                        </td>
                    </tr>
                `).join('');
                break;
        }
        
        tbody.innerHTML = html;
    }
    
    getRiskLevelBadge(level) {
        const classes = {
            'Low': 'badge-success',
            'Medium': 'badge-warning',
            'High': 'badge-danger',
            'Critical': 'badge-danger'
        };
        return `<span class="badge ${classes[level] || ''}">${level}</span>`;
    }
    
    getStatusBadge(status) {
        const classes = {
            'Active': 'badge-success',
            'Inactive': 'badge-danger',
            'Wanted': 'badge-danger',
            'Arrested': 'badge-warning',
            'Recovered': 'badge-success',
            'On Leave': 'badge-warning'
        };
        return `<span class="badge ${classes[status] || ''}">${status}</span>`;
    }
    
    showAddForm(recordType) {
        const modal = document.getElementById('recordModal');
        const formContainer = document.getElementById('formContainer');
        
        // Clear previous form
        formContainer.innerHTML = '';
        
        // Create form based on record type
        let formHTML = '';
        
        switch(recordType) {
            case 'fir':
                formHTML = `
                    <h3>Add New FIR</h3>
                    <div class="form-group">
                        <label>FIR Number:</label>
                        <input type="text" name="fir_number" required>
                    </div>
                    <div class="form-group">
                        <label>Date:</label>
                        <input type="date" name="fir_date" required>
                    </div>
                    <div class="form-group">
                        <label>Crime Type:</label>
                        <select name="crime_type_id" required>
                            <option value="">Select Crime Type</option>
                            <option value="1">Theft</option>
                            <option value="2">Burglary</option>
                            <option value="3">Assault</option>
                            <option value="4">Robbery</option>
                            <option value="5">Murder</option>
                            <option value="6">Rape</option>
                            <option value="7">Fraud</option>
                            <option value="8">Drug Trafficking</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Location:</label>
                        <select name="location_id" required>
                            <option value="">Select Location</option>
                            <option value="1">Downtown Market</option>
                            <option value="2">Industrial Area</option>
                            <option value="3">Residential Complex</option>
                            <option value="4">Railway Station</option>
                            <option value="5">Government Building</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Description:</label>
                        <textarea name="description" rows="4" required></textarea>
                    </div>
                `;
                break;
            case 'suspect':
                formHTML = `
                    <h3>Add New Suspect</h3>
                    <div class="form-group">
                        <label>First Name:</label>
                        <input type="text" name="first_name" required>
                    </div>
                    <div class="form-group">
                        <label>Last Name:</label>
                        <input type="text" name="last_name" required>
                    </div>
                    <div class="form-group">
                        <label>Date of Birth:</label>
                        <input type="date" name="date_of_birth" required>
                    </div>
                    <div class="form-group">
                        <label>Gender:</label>
                        <select name="gender" required>
                            <option value="Male">Male</option>
                            <option value="Female">Female</option>
                            <option value="Other">Other</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Contact Number:</label>
                        <input type="tel" name="contact_number">
                    </div>
                    <div class="form-group">
                        <label>Risk Level:</label>
                        <select name="risk_level">
                            <option value="Low">Low</option>
                            <option value="Medium">Medium</option>
                            <option value="High">High</option>
                            <option value="Critical">Critical</option>
                        </select>
                    </div>
                `;
                break;
            case 'victim':
                formHTML = `
                    <h3>Add New Victim</h3>
                    <div class="form-group">
                        <label>First Name:</label>
                        <input type="text" name="first_name" required>
                    </div>
                    <div class="form-group">
                        <label>Last Name:</label>
                        <input type="text" name="last_name" required>
                    </div>
                    <div class="form-group">
                        <label>Date of Birth:</label>
                        <input type="date" name="date_of_birth" required>
                    </div>
                    <div class="form-group">
                        <label>Gender:</label>
                        <select name="gender" required>
                            <option value="Male">Male</option>
                            <option value="Female">Female</option>
                            <option value="Other">Other</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Contact Number:</label>
                        <input type="tel" name="contact_number">
                    </div>
                    <div class="form-group">
                        <label>Address:</label>
                        <textarea name="address" rows="3"></textarea>
                    </div>
                `;
                break;
            case 'officer':
                formHTML = `
                    <h3>Add New Officer</h3>
                    <div class="form-group">
                        <label>Officer Name:</label>
                        <input type="text" name="officer_name" required>
                    </div>
                    <div class="form-group">
                        <label>Badge Number:</label>
                        <input type="text" name="badge_number" required>
                    </div>
                    <div class="form-group">
                        <label>Rank:</label>
                        <input type="text" name="rank" required>
                    </div>
                    <div class="form-group">
                        <label>Role:</label>
                        <select name="role" required>
                            <option value="Officer">Officer</option>
                            <option value="Inspector">Inspector</option>
                            <option value="Admin">Admin</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Station:</label>
                        <select name="station_id" required>
                            <option value="">Select Station</option>
                            <option value="1">Central Station</option>
                            <option value="2">North Station</option>
                        </select>
                    </div>
                `;
                break;
            case 'case-status':
                formHTML = `
                    <h3>Update Case Status</h3>
                    <div class="form-group">
                        <label>Status:</label>
                        <select name="status" required>
                            <option value="">Select Status</option>
                            <option value="Filed">Filed</option>
                            <option value="Under Investigation">Under Investigation</option>
                            <option value="Surveillance">Surveillance</option>
                            <option value="Arrest Warrant Issued">Arrest Warrant Issued</option>
                            <option value="Arrested">Arrested</option>
                            <option value="Charge Sheet Filed">Charge Sheet Filed</option>
                            <option value="Court Trial">Court Trial</option>
                            <option value="Closed">Closed</option>
                            <option value="Acquitted">Acquitted</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Notes:</label>
                        <textarea name="notes" rows="4"></textarea>
                    </div>
                `;
                break;
        }
        
        formContainer.innerHTML = formHTML;
        const form = document.getElementById('recordForm');
        form.dataset.recordType = recordType;
        form.dataset.mode = 'create';
        delete form.dataset.recordId;
        modal.classList.add('show');
    }
    
    setupModalHandlers() {
        const modal = document.getElementById('recordModal');
        const closeBtn = document.querySelector('.close');
        const cancelBtn = document.getElementById('cancelBtn');
        const form = document.getElementById('recordForm');
        
        closeBtn?.addEventListener('click', () => {
            modal.classList.remove('show');
        });
        
        cancelBtn?.addEventListener('click', () => {
            modal.classList.remove('show');
        });
        
        form?.addEventListener('submit', async (e) => {
            e.preventDefault();
            const recordType = form.dataset.recordType;
            const formData = new FormData(form);
            const data = Object.fromEntries(formData);
            
            await this.saveRecord(recordType, data);
            modal.classList.remove('show');
        });
        
        // Close modal when clicking outside
        window.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('show');
            }
        });
    }
    
    async saveRecord(recordType, data) {
        try {
            const token = localStorage.getItem('auth_token');
            const form = document.getElementById('recordForm');
            const mode = form.dataset.mode || 'create';
            const recordId = form.dataset.recordId;
            let endpoint = '';
            let method = 'POST';
            
            if (mode === 'edit') {
                method = 'PUT';
                switch(recordType) {
                    case 'fir': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/fir/update/${recordId}`; break;
                    case 'suspect': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/suspect/update/${recordId}`; break;
                    case 'victim': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/victim/update/${recordId}`; break;
                    case 'officer': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/officer/update/${recordId}`; break;
                }
            } else {
                switch(recordType) {
                    case 'fir': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/fir/create`; break;
                    case 'suspect': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/suspect/create`; break;
                    case 'victim': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/victim/create`; break;
                    case 'officer': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/officer/create`; break;
                    case 'case-status': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/case-status/update/${recordId}`; break;
                }
            }
            
            const response = await fetch(endpoint, {
                method: method,
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify(data)
            });
            
            if (response.ok) {
                this.showToast('Record saved successfully');
                this.loadModuleData(recordType === 'fir' ? 'fir' : recordType);
            } else {
                this.showToast('Failed to save record', true);
            }
        } catch (error) {
            console.error('Error saving record:', error);
            this.showToast('An error occurred', true);
        }
    }
    
    editRecord(recordType, recordId) {
        let record = null;
        if (this.currentData) {
            record = this.currentData.find(r => {
                if (recordType === 'fir') return r.fir_id == recordId;
                if (recordType === 'suspect') return r.suspect_id == recordId;
                if (recordType === 'victim') return r.victim_id == recordId;
                if (recordType === 'officer') return r.officer_id == recordId;
                return false;
            });
        }

        if (!record) {
            alert('Cannot find record data to edit.');
            return;
        }

        this.showAddForm(recordType);
        
        setTimeout(() => {
            const form = document.getElementById('recordForm');
            form.dataset.recordId = recordId;
            form.dataset.mode = 'edit';
            
            const title = form.parentElement.querySelector('h3');
            if (title) title.textContent = `Edit ${recordType.charAt(0).toUpperCase() + recordType.slice(1)}`;
            
            for (const key in record) {
                const input = form.querySelector(`[name="${key}"]`);
                if (input) {
                    if (input.type === 'date' && record[key]) {
                        try {
                            const d = new Date(record[key]);
                            input.value = d.toISOString().split('T')[0];
                        } catch(e) {}
                    } else {
                        input.value = record[key];
                    }
                }
            }
        }, 50);
    }
    
    async deleteRecord(recordType, recordId) {
        // Create custom confirm DOM overlay to prevent browser blocking
        const overlay = document.createElement('div');
        overlay.style.position = 'fixed';
        overlay.style.top = '0';
        overlay.style.left = '0';
        overlay.style.width = '100%';
        overlay.style.height = '100%';
        overlay.style.backgroundColor = 'rgba(0,0,0,0.6)';
        overlay.style.display = 'flex';
        overlay.style.alignItems = 'center';
        overlay.style.justifyContent = 'center';
        overlay.style.zIndex = '99999';

        const dialog = document.createElement('div');
        dialog.style.backgroundColor = 'white';
        dialog.style.padding = '30px';
        dialog.style.borderRadius = '8px';
        dialog.style.textAlign = 'center';
        dialog.style.boxShadow = '0 4px 15px rgba(0,0,0,0.3)';
        dialog.style.fontFamily = 'Arial, sans-serif';
        
        dialog.innerHTML = `
            <h3 style="margin-top:0; color:#333;">Confirm Deletion</h3>
            <p style="color:#666; margin-bottom:25px;">Are you sure you want to delete this record?</p>
            <div>
                <button id="customConfirmYes" class="btn-primary" style="margin-right:15px; background-color:#dc3545;">Delete</button>
                <button id="customConfirmNo" class="btn-secondary">Cancel</button>
            </div>
        `;

        overlay.appendChild(dialog);
        document.body.appendChild(overlay);

        document.getElementById('customConfirmNo').onclick = () => {
            document.body.removeChild(overlay);
        };

        document.getElementById('customConfirmYes').onclick = async () => {
            document.body.removeChild(overlay);
            
            try {
                const token = localStorage.getItem('auth_token');
                let endpoint = '';
                switch(recordType) {
                    case 'fir': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/fir/delete/${recordId}`; break;
                    case 'suspect': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/suspect/delete/${recordId}`; break;
                    case 'victim': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/victim/delete/${recordId}`; break;
                    case 'officer': endpoint = `${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/officer/delete/${recordId}`; break;
                }
                
                const response = await fetch(endpoint, {
                    method: 'DELETE',
                    headers: {
                        'Authorization': `Bearer ${token}`
                    }
                });
                
                if (response.ok) {
                    this.showToast('Record deleted successfully');
                    this.loadModuleData(recordType);
                } else {
                    const resData = await response.json();
                    this.showToast('Failed to delete record: ' + (resData.message || ''), true);
                }
            } catch (error) {
                console.error('Error deleting record:', error);
                this.showToast('An error occurred while deleting.', true);
            }
        };
    }
    
    showToast(message, isError = false) {
        const toast = document.createElement('div');
        toast.textContent = message;
        toast.style.position = 'fixed';
        toast.style.bottom = '20px';
        toast.style.right = '20px';
        toast.style.backgroundColor = isError ? '#dc3545' : '#28a745';
        toast.style.color = 'white';
        toast.style.padding = '15px 25px';
        toast.style.borderRadius = '5px';
        toast.style.boxShadow = '0 2px 10px rgba(0,0,0,0.2)';
        toast.style.zIndex = '99999';
        toast.style.fontFamily = 'Arial, sans-serif';
        document.body.appendChild(toast);
        
        setTimeout(() => {
            toast.style.opacity = '0';
            toast.style.transition = 'opacity 0.5s ease';
            setTimeout(() => document.body.removeChild(toast), 500);
        }, 3000);
    }
    
    updateCaseStatus(firId) {
        this.showAddForm('case-status');
        setTimeout(() => {
            const form = document.getElementById('recordForm');
            form.dataset.recordId = firId;
            form.dataset.mode = 'create'; // We are appending a new status record
        }, 50);
    }
    
    async runPrediction() {
        alert('Running crime prediction analysis...');
        
        try {
            const token = localStorage.getItem('auth_token');
            const response = await fetch(`${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/prediction/run`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            
            if (response.ok) {
                const data = await response.json();
                this.displayPredictionResults(data);
            }
        } catch (error) {
            console.error('Error running prediction:', error);
        }
    }
    
    displayPredictionResults(data) {
        const resultsDiv = document.getElementById('predictionResults');
        resultsDiv.innerHTML = `
            <h4>Prediction Results</h4>
            <p><strong>High Risk Locations:</strong> ${data.high_risk_locations?.join(', ') || 'None'}</p>
            <p><strong>Peak Crime Hours:</strong> ${data.peak_hours?.join(', ') || 'N/A'}</p>
            <p><strong>Predicted Crime Rate:</strong> ${data.predicted_rate || 'N/A'}%</p>
        `;
    }
    
    viewPredictionReport() {
        alert('Prediction Report - Feature coming soon');
    }
    
    logout() {
        localStorage.clear();
        window.location.href = 'login.html';
    }
}

// Initialize dashboard when page loads
const dashboard = new Dashboard();
