import React, { useEffect, useState } from 'react';
import { BarChart3 } from 'lucide-react';
import { getAnalytics } from '../services/api';

const Reports = () => {
    const [stats, setStats] = useState({ total: 0, critical: 0, suspicious: 0 });

    useEffect(() => {
        const fetchStats = () => getAnalytics().then(res => setStats(res.data)).catch(console.error);
        fetchStats();
        const interval = setInterval(fetchStats, 5000); // Update every 5s
        return () => clearInterval(interval);
    }, []);

    return (
        <div className="grid grid-cols-3 gap-4 h-full">
            <div className="bg-slate-800 rounded p-4 border border-slate-700 flex flex-col justify-center items-center">
                <span className="text-slate-400 text-xs uppercase tracking-wider">Total Alerts</span>
                <span className="text-2xl font-bold text-white">{stats.total}</span>
            </div>
            <div className="bg-slate-800 rounded p-4 border border-slate-700 flex flex-col justify-center items-center">
                <span className="text-slate-400 text-xs uppercase tracking-wider">Critical</span>
                <span className="text-2xl font-bold text-red-500">{stats.critical}</span>
            </div>
            <div className="bg-slate-800 rounded p-4 border border-slate-700 flex flex-col justify-center items-center">
                <span className="text-slate-400 text-xs uppercase tracking-wider">Suspicious</span>
                <span className="text-2xl font-bold text-amber-500">{stats.suspicious}</span>
            </div>
        </div>
    );
};

export default Reports;
