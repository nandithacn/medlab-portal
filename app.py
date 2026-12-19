<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MedLab Pro — Report Management Portal</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" />
  <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css" rel="stylesheet" />
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
  <style>
    :root {
      --bg: #f1f5ff;
      --card: #ffffff;
    }
    body {
      background: linear-gradient(135deg, #eef2ff 0%, #f0fdfa 50%, #fdf2f8 100%);
      min-height: 100vh;
      font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    }
    .hero-nav {
      background: linear-gradient(90deg, #4f46e5 0%, #0ea5e9 55%, #14b8a6 100%);
      box-shadow: 0 4px 20px rgba(79, 70, 229, 0.25);
    }
    .kpi-card {
      border: none;
      border-radius: 18px;
      color: #fff;
      box-shadow: 0 10px 25px rgba(15, 23, 42, 0.08);
      transition: transform 0.2s ease;
    }
    .kpi-card:hover { transform: translateY(-4px); }
    .kpi-total { background: linear-gradient(135deg, #6366f1, #4f46e5); }
    .kpi-normal { background: linear-gradient(135deg, #10b981, #059669); }
    .kpi-critical { background: linear-gradient(135deg, #f43f5e, #e11d48); }
    .kpi-pending { background: linear-gradient(135deg, #f59e0b, #d97706); }
    .kpi-followup { background: linear-gradient(135deg, #06b6d4, #0284c7); }

    .glass-card {
      background: rgba(255, 255, 255, 0.92);
      backdrop-filter: blur(8px);
      border: 1px solid rgba(255, 255, 255, 0.8);
      border-radius: 18px;
      box-shadow: 0 8px 30px rgba(15, 23, 42, 0.06);
    }
    .status-select {
      border-radius: 999px;
      font-weight: 600;
      font-size: 0.8rem;
      padding: 4px 28px 4px 12px;
      border: 2px solid transparent;
      cursor: pointer;
    }
    .status-Normal { background-color: #d1fae5; color: #065f46; border-color: #6ee7b7; }
    .status-Critical { background-color: #ffe4e6; color: #9f1239; border-color: #fda4af; }
    .status-Pending\ Review { background-color: #fef3c7; color: #92400e; border-color: #fcd34d; }
    .status-Follow-up { background-color: #e0f2fe; color: #075985; border-color: #7dd3fc; }
    .table thead th {
      background: #f8fafc;
      color: #475569;
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      border-bottom: 2px solid #e2e8f0;
    }
    .badge-cat {
      background: #ede9fe;
      color: #5b21b6;
      font-weight: 600;
    }
  </style>
</head>
<body>
  <!-- Header -->
  <nav class="navbar hero-nav navbar-dark py-3 mb-4">
    <div class="container-fluid px-4">
      <a class="navbar-brand d-flex align-items-center gap-2 fw-bold fs-4" href="#">
        <i class="bi bi-heart-pulse-fill"></i>
        MedLab Pro Portal
      </a>
      <div class="d-flex gap-2">
        <button class="btn btn-light fw-semibold rounded-pill px-3 shadow-sm" data-bs-toggle="modal" data-bs-target="#addReportModal">
          <i class="bi bi-plus-circle-fill text-primary me-1"></i> New Lab Report
        </button>
      </div>
    </div>
  </nav>

  <div class="container-fluid px-4 pb-5">
    <!-- KPI Cards -->
    <div class="row g-3 mb-4">
      <div class="col-6 col-md">
        <div class="card kpi-card kpi-total p-3">
          <div class="d-flex justify-content-between align-items-center">
            <div>
              <div class="small opacity-75">Total Reports</div>
              <div class="fs-2 fw-bold" id="kpiTotal">0</div>
            </div>
            <i class="bi bi-file-earmark-medical fs-1 opacity-50"></i>
          </div>
        </div>
      </div>
      <div class="col-6 col-md">
        <div class="card kpi-card kpi-normal p-3">
          <div class="d-flex justify-content-between align-items-center">
            <div>
              <div class="small opacity-75">Normal</div>
              <div class="fs-2 fw-bold" id="kpiNormal">0</div>
            </div>
            <i class="bi bi-check-circle-fill fs-1 opacity-50"></i>
          </div>
        </div>
      </div>
      <div class="col-6 col-md">
        <div class="card kpi-card kpi-critical p-3">
          <div class="d-flex justify-content-between align-items-center">
            <div>
              <div class="small opacity-75">Critical</div>
              <div class="fs-2 fw-bold" id="kpiCritical">0</div>
            </div>
            <i class="bi bi-exclamation-triangle-fill fs-1 opacity-50"></i>
          </div>
        </div>
      </div>
      <div class="col-6 col-md">
        <div class="card kpi-card kpi-pending p-3">
          <div class="d-flex justify-content-between align-items-center">
            <div>
              <div class="small opacity-75">Pending Review</div>
              <div class="fs-2 fw-bold" id="kpiPending">0</div>
            </div>
            <i class="bi bi-hourglass-split fs-1 opacity-50"></i>
          </div>
        </div>
      </div>
      <div class="col-6 col-md">
        <div class="card kpi-card kpi-followup p-3">
          <div class="d-flex justify-content-between align-items-center">
            <div>
              <div class="small opacity-75">Follow-up</div>
              <div class="fs-2 fw-bold" id="kpiFollowup">0</div>
            </div>
            <i class="bi bi-calendar2-check-fill fs-1 opacity-50"></i>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Row -->
    <div class="row g-4 mb-4">
      <div class="col-lg-5">
        <div class="card glass-card p-3 h-100">
          <h6 class="fw-bold text-dark mb-3"><i class="bi bi-pie-chart-fill text-primary me-2"></i>Reports by Status</h6>
          <div style="height: 240px; position: relative;">
            <canvas id="statusChart"></canvas>
          </div>
        </div>
      </div>
      <div class="col-lg-7">
        <div class="card glass-card p-3 h-100">
          <h6 class="fw-bold text-dark mb-3"><i class="bi bi-bar-chart-fill text-info me-2"></i>Tests by Department / Category</h6>
          <div style="height: 240px; position: relative;">
            <canvas id="categoryChart"></canvas>
          </div>
        </div>
      </div>
    </div>

    <!-- Filter Bar + Table -->
    <div class="card glass-card p-3">
      <div class="row g-2 align-items-center mb-3">
        <div class="col-md-4">
          <div class="input-group">
            <span class="input-group-text bg-white border-end-0"><i class="bi bi-search text-muted"></i></span>
            <input type="text" id="searchInput" class="form-control border-start-0" placeholder="Search patient, ID, test, doctor..." />
          </div>
        </div>
        <div class="col-6 col-md-2">
          <select id="statusFilter" class="form-select">
            <option value="All">All Statuses</option>
            <option value="Normal">Normal</option>
            <option value="Critical">Critical</option>
            <option value="Pending Review">Pending Review</option>
            <option value="Follow-up">Follow-up</option>
          </select>
        </div>
        <div class="col-6 col-md-2">
          <select id="categoryFilter" class="form-select">
            <option value="All">All Categories</option>
            <option value="Hematology">Hematology</option>
            <option value="Biochemistry">Biochemistry</option>
            <option value="Endocrinology">Endocrinology</option>
            <option value="Cardiology">Cardiology</option>
            <option value="Microbiology">Microbiology</option>
            <option value="General">General</option>
          </select>
        </div>
        <div class="col-6 col-md-2">
          <select id="genderFilter" class="form-select">
            <option value="All">All Genders</option>
            <option value="Male">Male</option>
            <option value="Female">Female</option>
            <option value="Other">Other</option>
          </select>
        </div>
        <div class="col-6 col-md-2 text-end">
          <button id="resetFiltersBtn" class="btn btn-outline-secondary w-100 rounded-pill">
            <i class="bi bi-arrow-counterclockwise me-1"></i> Reset
          </button>
        </div>
      </div>

      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead>
            <tr>
              <th>Patient ID</th>
              <th>Patient Details</th>
              <th>Doctor</th>
              <th>Category</th>
              <th>Test & Result</th>
              <th>Normal Range</th>
              <th>Date</th>
              <th>Status (Live Change)</th>
              <th class="text-end">Action</th>
            </tr>
          </thead>
          <tbody id="reportsTableBody"></tbody>
        </table>
      </div>
      <div id="emptyState" class="text-center py-4 text-muted d-none">
        <i class="bi bi-inbox fs-2 d-block mb-1"></i> No matching lab reports found.
      </div>
    </div>
  </div>

  <!-- Add Report Modal -->
  <div class="modal fade" id="addReportModal" tabindex="-1">
    <div class="modal-dialog modal-lg modal-dialog-centered">
      <div class="modal-content border-0 rounded-4 shadow">
        <div class="modal-header hero-nav text-white rounded-top-4">
          <h5 class="modal-title fw-bold"><i class="bi bi-plus-circle me-2"></i>Add New Lab Report</h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
        </div>
        <form id="addReportForm">
          <div class="modal-body p-4">
            <div class="row g-3">
              <div class="col-md-4">
                <label class="form-label fw-semibold">Patient ID</label>
                <input type="text" class="form-control" name="patient_id" placeholder="e.g. PT-1006" />
              </div>
              <div class="col-md-5">
                <label class="form-label fw-semibold">Patient Name *</label>
                <input type="text" class="form-control" name="patient_name" required placeholder="Full name" />
              </div>
              <div class="col-md-3">
                <label class="form-label fw-semibold">Age *</label>
                <input type="number" class="form-control" name="age" min="0" max="120" required value="30" />
              </div>
              <div class="col-md-4">
                <label class="form-label fw-semibold">Gender</label>
                <select class="form-select" name="gender">
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                  <option value="Other">Other</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label fw-semibold">Referring Doctor</label>
                <input type="text" class="form-control" name="doctor" placeholder="Dr. Name" required />
              </div>
              <div class="col-md-4">
                <label class="form-label fw-semibold">Category</label>
                <select class="form-select" name="category">
                  <option value="Hematology">Hematology</option>
                  <option value="Biochemistry">Biochemistry</option>
                  <option value="Endocrinology">Endocrinology</option>
                  <option value="Cardiology">Cardiology</option>
                  <option value="Microbiology">Microbiology</option>
                  <option value="General">General</option>
                </select>
              </div>
              <div class="col-md-5">
                <label class="form-label fw-semibold">Test Name *</label>
                <input type="text" class="form-control" name="test_name" required placeholder="e.g. Fasting Blood Sugar" />
              </div>
              <div class="col-md-3">
                <label class="form-label fw-semibold">Result Value *</label>
                <input type="text" class="form-control" name="result_value" required placeholder="e.g. 95 mg/dL" />
              </div>
              <div class="col-md-4">
                <label class="form-label fw-semibold">Normal Range</label>
                <input type="text" class="form-control" name="normal_range" placeholder="e.g. 70 - 100 mg/dL" />
              </div>
              <div class="col-md-4">
                <label class="form-label fw-semibold">Status</label>
                <select class="form-select" name="status">
                  <option value="Normal">Normal</option>
                  <option value="Critical">Critical</option>
                  <option value="Pending Review">Pending Review</option>
                  <option value="Follow-up">Follow-up</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label fw-semibold">Report Date</label>
                <input type="date" class="form-control" name="date" />
              </div>
              <div class="col-md-12">
                <label class="form-label fw-semibold">Clinical Notes</label>
                <textarea class="form-control" name="notes" rows="2" placeholder="Optional observations or remarks..."></textarea>
              </div>
            </div>
          </div>
          <div class="modal-footer bg-light rounded-bottom-4">
            <button type="button" class="btn btn-secondary rounded-pill px-4" data-bs-dismiss="modal">Cancel</button>
            <button type="submit" class="btn btn-primary rounded-pill px-4 fw-semibold">
              <i class="bi bi-check2-circle me-1"></i> Save Report
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
  <script>
    let allReports = [];
    let statusChart, categoryChart;

    async function loadReports() {
      const res = await fetch('/api/reports');
      allReports = await res.json();
      renderAll();
    }

    function getFilteredReports() {
      const q = document.getElementById('searchInput').value.toLowerCase();
      const status = document.getElementById('statusFilter').value;
      const cat = document.getElementById('categoryFilter').value;
      const gender = document.getElementById('genderFilter').value;

      return allReports.filter(r => {
        const matchQ = !q || [r.patient_id, r.patient_name, r.test_name, r.doctor, r.notes].join(' ').toLowerCase().includes(q);
        const matchStatus = status === 'All' || r.status === status;
        const matchCat = cat === 'All' || r.category === cat;
        const matchGender = gender === 'All' || r.gender === gender;
        return matchQ && matchStatus && matchCat && matchGender;
      });
    }

    function renderAll() {
      const filtered = getFilteredReports();
      renderKPIs(filtered);
      renderTable(filtered);
      renderCharts(filtered);
    }

    function renderKPIs(data) {
      document.getElementById('kpiTotal').textContent = data.length;
      document.getElementById('kpiNormal').textContent = data.filter(r => r.status === 'Normal').length;
      document.getElementById('kpiCritical').textContent = data.filter(r => r.status === 'Critical').length;
      document.getElementById('kpiPending').textContent = data.filter(r => r.status === 'Pending Review').length;
      document.getElementById('kpiFollowup').textContent = data.filter(r => r.status === 'Follow-up').length;
    }

    function renderTable(data) {
      const tbody = document.getElementById('reportsTableBody');
      const empty = document.getElementById('emptyState');
      if (data.length === 0) {
        tbody.innerHTML = '';
        empty.classList.remove('d-none');
        return;
      }
      empty.classList.add('d-none');

      const statuses = ['Normal', 'Critical', 'Pending Review', 'Follow-up'];
      tbody.innerHTML = data.map(r => `
        <tr>
          <td class="fw-bold text-primary">${r.patient_id}</td>
          <td>
            <div class="fw-semibold">${r.patient_name}</div>
            <div class="small text-muted">${r.age} yrs • ${r.gender}</div>
          </td>
          <td>${r.doctor}</td>
          <td><span class="badge badge-cat rounded-pill px-2 py-1">${r.category}</span></td>
          <td>
            <div class="fw-semibold">${r.test_name}</div>
            <div class="small text-dark fw-bold">${r.result_value}</div>
            ${r.notes ? `<div class="small text-muted fst-italic">${r.notes}</div>` : ''}
          </td>
          <td class="small text-muted">${r.normal_range}</td>
          <td class="small">${r.date}</td>
          <td>
            <select class="form-select status-select status-${r.status}" onchange="changeStatus(${r.id}, this)">
              ${statuses.map(s => `<option value="${s}" ${r.status === s ? 'selected' : ''}>${s}</option>`).join('')}
            </select>
          </td>
          <td class="text-end">
            <button class="btn btn-sm btn-outline-danger rounded-pill" onclick="deleteReport(${r.id})" title="Delete">
              <i class="bi bi-trash"></i>
            </button>
          </td>
        </tr>
      `).join('');
    }

    function renderCharts(data) {
      // Status Doughnut Chart
      const statusLabels = ['Normal', 'Critical', 'Pending Review', 'Follow-up'];
      const statusCounts = statusLabels.map(s => data.filter(r => r.status === s).length);

      if (statusChart) statusChart.destroy();
      statusChart = new Chart(document.getElementById('statusChart'), {
        type: 'doughnut',
        data: {
          labels: statusLabels,
          datasets: [{
            data: statusCounts,
            backgroundColor: ['#10b981', '#f43f5e', '#f59e0b', '#06b6d4'],
            borderWidth: 2,
            borderColor: '#fff'
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { position: 'bottom' } }
        }
      });

      // Category Bar Chart
      const cats = [...new Set(data.map(r => r.category))];
      const catCounts = cats.map(c => data.filter(r => r.category === c).length);

      if (categoryChart) categoryChart.destroy();
      categoryChart = new Chart(document.getElementById('categoryChart'), {
        type: 'bar',
        data: {
          labels: cats.length ? cats : ['None'],
          datasets: [{
            label: 'Reports',
            data: catCounts.length ? catCounts : [0],
            backgroundColor: ['#6366f1', '#0ea5e9', '#14b8a6', '#f43f5e', '#f59e0b', '#8b5cf6'],
            borderRadius: 8
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: { y: { beginAtZero: true, ticks: { stepSize: 1 } } }
        }
      });
    }

    async function changeStatus(id, selectEl) {
      const newStatus = selectEl.value;
      const res = await fetch(`/api/reports/${id}/status`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: newStatus })
      });
      if (res.ok) {
        const updated = await res.json();
        const idx = allReports.findIndex(r => r.id === id);
        if (idx !== -1) allReports[idx] = updated;
        renderAll();
      }
    }

    async function deleteReport(id) {
      if (!confirm('Delete this lab report?')) return;
      await fetch(`/api/reports/${id}`, { method: 'DELETE' });
      allReports = allReports.filter(r => r.id !== id);
      renderAll();
    }

    document.getElementById('addReportForm').addEventListener('submit', async (e) => {
      e.preventDefault();
      const formData = Object.fromEntries(new FormData(e.target).entries());
      const res = await fetch('/api/reports', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      if (res.ok) {
        const created = await res.json();
        allReports.unshift(created);
        renderAll();
        e.target.reset();
        bootstrap.Modal.getInstance(document.getElementById('addReportModal')).hide();
      }
    });

    ['searchInput', 'statusFilter', 'categoryFilter', 'genderFilter'].forEach(id => {
      document.getElementById(id).addEventListener('input', renderAll);
      document.getElementById(id).addEventListener('change', renderAll);
    });

    document.getElementById('resetFiltersBtn').addEventListener('click', () => {
      document.getElementById('searchInput').value = '';
      document.getElementById('statusFilter').value = 'All';
      document.getElementById('categoryFilter').value = 'All';
      document.getElementById('genderFilter').value = 'All';
      renderAll();
    });

    loadReports();
  </script>
</body>
</html>