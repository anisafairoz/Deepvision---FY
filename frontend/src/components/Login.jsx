import React, { useState } from 'react';
import { loginUser } from '../services/api';

const Login = ({ onLogin }) => {
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const [error, setError] = useState('');

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');

        try {
            const res = await loginUser({ username, password });
            onLogin(res.data.token);
        } catch (err) {
            console.error("Login Error:", err);

            // Check for network error (Backend down)
            if (err.code === "ERR_NETWORK" || !err.response) {
                // Fallback for demo purposes if backend isn't running
                if (username === 'admin' && password === 'admin123') {
                    alert("Backend unreachable. Logging in with Offline Mode.");
                    onLogin('mock-offline-token');
                    return;
                }
                setError('Cannot connect to server. Ensure backend is running via "python app.py"');
            } else if (err.response && err.response.status === 401) {
                setError('Invalid username or password.');
            } else {
                setError('Login failed. Check console for details.');
            }
        }
    };

    return (
        <div className="flex flex-col items-center justify-center h-[80vh]">
            <div className="w-full max-w-md bg-slate-850 p-8 rounded-lg shadow-xl border border-slate-800">
                <h2 className="text-2xl font-bold text-center mb-6 text-white">System Access</h2>
                {error && <div className="bg-red-500/10 text-red-500 p-3 rounded mb-4 text-center">{error}</div>}
                <form onSubmit={handleSubmit} className="space-y-4">
                    <div>
                        <label className="block text-sm text-slate-400 mb-1">Operator ID</label>
                        <input
                            type="text"
                            className="w-full bg-slate-900 border border-slate-700 rounded p-2 text-white focus:border-blue-500 focus:outline-none"
                            value={username}
                            onChange={(e) => setUsername(e.target.value)}
                        />
                    </div>
                    <div>
                        <label className="block text-sm text-slate-400 mb-1">Passcode</label>
                        <input
                            type="password"
                            className="w-full bg-slate-900 border border-slate-700 rounded p-2 text-white focus:border-blue-500 focus:outline-none"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                        />
                    </div>
                    <button
                        type="submit"
                        className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded transition-colors"
                    >
                        Authenticate
                    </button>
                </form>
            </div>
        </div>
    );
};

export default Login;
