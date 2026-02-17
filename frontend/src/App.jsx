import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import Login from './components/Login';
import Dashboard from './components/Dashboard';

function App() {
    // Bypassing login for demo purposes as requested
    const [isAuthenticated, setIsAuthenticated] = useState(true);

    const handleLogin = (token) => {
        localStorage.setItem('token', token);
        setIsAuthenticated(true);
    };

    const handleLogout = () => {
        localStorage.removeItem('token');
        setIsAuthenticated(false);
    };

    return (
        <Router>
            <div className="min-h-screen bg-slate-900 text-gray-100 flex flex-col">
                {isAuthenticated && <Navbar onLogout={handleLogout} />}
                <div className="flex-1 p-4">
                    <Routes>
                        <Route
                            path="/login"
                            element={!isAuthenticated ? <Login onLogin={handleLogin} /> : <Navigate to="/" />}
                        />
                        <Route
                            path="/"
                            element={isAuthenticated ? <Dashboard /> : <Navigate to="/login" />}
                        />
                    </Routes>
                </div>
            </div>
        </Router>
    );
}

export default App;
