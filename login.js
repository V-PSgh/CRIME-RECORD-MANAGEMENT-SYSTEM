// Crime Record Management System - Login Script

document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const station = document.getElementById('station').value;
    
    // Validate inputs
    if (!username || !password || !station) {
        alert('Please fill all fields');
        return;
    }
    
    try {
        // Send login request to backend
        const response = await fetch(`${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}:5000/api/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                username: username,
                password: password,
                station_id: station
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Store token and user info in localStorage
            localStorage.setItem('auth_token', data.token);
            localStorage.setItem('user_id', data.user_id);
            localStorage.setItem('officer_name', data.officer_name);
            localStorage.setItem('role', data.role);
            
            // Redirect to dashboard
            window.location.href = 'dashboard.html';
        } else {
            alert(data.message || 'Login failed');
        }
    } catch (error) {
        console.error('Login error:', error);
        alert('An error occurred during login');
    }
});
