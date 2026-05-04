const API_BASE = "http://localhost:5000/api";

// Evaluation Logic
if (document.getElementById('eval-form')) {
    document.getElementById('eval-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const btn = document.getElementById('eval-btn');
        const loader = document.getElementById('eval-loader');
        const results = document.getElementById('results-card');
        
        btn.disabled = true;
        loader.style.display = 'block';
        results.style.display = 'none';

        const data = {
            question: document.getElementById('question').value,
            model_answer: document.getElementById('model_answer').value,
            student_answer: document.getElementById('student_answer').value,
            total_marks: document.getElementById('total_marks').value,
            model_type: document.getElementById('model_type').value
        };

        try {
            const response = await fetch(`${API_BASE}/evaluate`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            const result = await response.json();
            
            if (response.ok) {
                document.getElementById('res-marks').textContent = `${result.predicted_marks}/${data.total_marks}`;
                document.getElementById('res-sim').textContent = `${result.similarity_score}%`;
                document.getElementById('res-feedback').textContent = result.feedback;
                
                results.style.display = 'block';
                results.scrollIntoView({ behavior: 'smooth' });
            } else {
                alert(result.error || "Evaluation failed.");
            }
        } catch (err) {
            console.error(err);
            alert("Connection error. Is the backend running?");
        } finally {
            btn.disabled = false;
            loader.style.display = 'none';
        }
    });
}

// History Logic
async function loadHistory() {
    const body = document.getElementById('history-body');
    if (!body) return;

    try {
        const response = await fetch(`${API_BASE}/history`);
        const history = await response.json();
        
        body.innerHTML = '';
        history.forEach(item => {
            const row = document.createElement('tr');
            const date = new Date(item.timestamp).toLocaleDateString();
            const badgeClass = item.model_type === 'Neural' ? 'badge-neural' : 'badge-rule';
            
            row.innerHTML = `
                <td>${date}</td>
                <td><div style="max-width: 300px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;" title="${item.question}">${item.question}</div></td>
                <td><span class="badge ${badgeClass}">${item.model_type}</span></td>
                <td><strong style="color: var(--accent-color)">${item.predicted_marks}</strong>/${item.total_marks}</td>
                <td>
                    <div style="display: flex; align-items: center; gap: 0.5rem;">
                        <div style="flex: 1; height: 6px; background: rgba(255,255,255,0.05); border-radius: 3px; overflow: hidden;">
                            <div style="width: ${item.similarity_score}%; height: 100%; background: var(--accent-color); box-shadow: 0 0 8px var(--accent-glow);"></div>
                        </div>
                        <span style="font-size: 0.85rem; min-width: 40px;">${item.similarity_score}%</span>
                    </div>
                </td>
            `;
            body.appendChild(row);
        });
    } catch (err) {
        console.error("Failed to load history:", err);
    }
}

async function clearHistory() {
    if (!confirm("Are you sure you want to permanently delete all evaluation history?")) return;
    
    const btn = document.getElementById('clear-history-btn');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Clearing...';

    try {
        const response = await fetch(`${API_BASE}/history`, { method: 'DELETE' });
        if (response.ok) {
            await loadHistory();
        } else {
            alert("Failed to clear history.");
        }
    } catch (err) {
        console.error(err);
        alert("Connection error.");
    } finally {
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-trash-alt"></i> Clear All';
    }
}

// Upload Logic
if (document.getElementById('upload-form')) {
    document.getElementById('upload-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const btn = document.getElementById('upload-btn');
        const loader = document.getElementById('upload-loader');
        const fileInput = document.getElementById('dataset_file');
        const msg = document.getElementById('upload-message');
        
        if (!fileInput.files[0]) return;
        
        const formData = new FormData();
        formData.append('file', fileInput.files[0]);
        
        btn.disabled = true;
        loader.style.display = 'block';
        msg.textContent = '';

        try {
            const response = await fetch(`${API_BASE}/upload`, {
                method: 'POST',
                body: formData
            });
            const result = await response.json();
            
            if (response.ok) {
                msg.style.color = 'var(--success-color)';
                msg.textContent = result.message;
                
                // Show preview
                const previewSection = document.getElementById('dataset-preview-section');
                const previewBody = document.getElementById('dataset-body');
                const countBadge = document.getElementById('record-count');
                
                previewSection.style.display = 'block';
                countBadge.textContent = `${result.total_records} Records`;
                previewBody.innerHTML = '';
                
                result.preview.forEach(row => {
                    const tr = document.createElement('tr');
                    tr.innerHTML = `
                        <td><div style="max-width: 200px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${row.questions}</div></td>
                        <td><div style="max-width: 200px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${row.model_answer}</div></td>
                        <td><div style="max-width: 200px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${row.student_answer}</div></td>
                        <td>${row.teacher_marks}</td>
                        <td>${row.total_marks}</td>
                    `;
                    previewBody.appendChild(tr);
                });
                previewSection.scrollIntoView({ behavior: 'smooth' });
            } else {
                msg.style.color = 'var(--error-color)';
                msg.textContent = result.error || "Upload failed.";
            }
        } catch (err) {
            console.error(err);
            msg.style.color = 'var(--error-color)';
            msg.textContent = "Connection error.";
        } finally {
            btn.disabled = false;
            loader.style.display = 'none';
        }
    });
}
