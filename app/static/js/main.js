// Core Frontend Logic

async function fetchDashboardStats() {
    const container = document.getElementById('stats-container');
    const threatsList = document.getElementById('recent-threats');
    
    if(!container || !threatsList) return;

    try {
        const res = await fetch('/api/dashboard-stats');
        const data = await res.json();
        
        // Update Stats
        container.innerHTML = `
            <div class="stat-card glass-panel">
                <div class="stat-icon primary"><i class="fa-solid fa-database"></i></div>
                <div class="stat-info">
                    <h3 class="counter" data-target="${data.total_iocs}">${data.total_iocs}</h3>
                    <p>Total IoCs</p>
                </div>
            </div>
            <div class="stat-card glass-panel">
                <div class="stat-icon warning"><i class="fa-solid fa-spinner fa-spin"></i></div>
                <div class="stat-info">
                    <h3>${data.active_sweeps}</h3>
                    <p>Active Sweeps</p>
                </div>
            </div>
            <div class="stat-card glass-panel">
                <div class="stat-icon success"><i class="fa-solid fa-check-double"></i></div>
                <div class="stat-info">
                    <h3>${data.completed_sweeps}</h3>
                    <p>Completed Sweeps</p>
                </div>
            </div>
        `;

        // Update Threats
        if(data.recent_threats.length === 0) {
            threatsList.innerHTML = '<p class="text-muted" style="padding:1rem">No high-risk threats detected recently.</p>';
        } else {
            threatsList.innerHTML = data.recent_threats.map(t => `
                <li class="threat-item">
                    <div class="threat-main">
                        <span class="threat-val">${t.value}</span>
                        <span class="threat-meta">Type: ${t.type} | Source: ${t.source}</span>
                    </div>
                    <span class="badge badge-danger">Risk: ${t.risk_score}</span>
                </li>
            `).join('');
        }
    } catch (e) {
        console.error("Failed to fetch dashboard stats", e);
    }
}

async function fetchSweepResults() {
    const tbody = document.getElementById('results-table-body');
    if(!tbody) return;

    try {
        const res = await fetch('/api/sweeps');
        const data = await res.json();
        
        if(data.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center text-muted">No sweeps executed yet.</td></tr>';
            return;
        }

        tbody.innerHTML = data.map(s => {
            const date = new Date(s.created_at).toLocaleString();
            let statusBadge = '';
            if(s.status === 'Completed') statusBadge = '<span class="badge badge-success">Completed</span>';
            else if(s.status === 'Failed') statusBadge = '<span class="badge badge-danger">Failed</span>';
            else statusBadge = '<span class="badge badge-warning"><i class="fa-solid fa-circle-notch fa-spin"></i> Pending</span>';
            
            return `
                <tr>
                    <td class="text-muted" style="font-size:0.9rem">${date}</td>
                    <td class="threat-val">${s.ioc_value || 'N/A'}</td>
                    <td><span class="badge badge-primary">${s.siem_type}</span></td>
                    <td><span class="code-cell" title="${s.query_executed.replace(/"/g, '&quot;')}">${s.query_executed}</span></td>
                    <td><strong>${s.hit_count}</strong></td>
                    <td>${statusBadge}</td>
                </tr>
            `;
        }).join('');
    } catch (e) {
        console.error("Failed to fetch results", e);
    }
}
