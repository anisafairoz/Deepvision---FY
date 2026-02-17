import React, { useEffect, useState } from 'react';
import { AlertTriangle, Check, X } from 'lucide-react';
import { getAlerts, submitFeedback } from '../services/api';

const AlertsPanel = () => {
    const [alerts, setAlerts] = useState([]);

    const fetchAlerts = async () => {
        try {
            const res = await getAlerts();
            setAlerts(res.data);
        } catch (error) {
            console.error('Failed to fetch alerts', error);
        }
    };

    useEffect(() => {
        fetchAlerts();
        const interval = setInterval(fetchAlerts, 5000); // Poll every 5s
        return () => clearInterval(interval);
    }, []);

    const handleFeedback = async (id, status) => {
        try {
            await submitFeedback(id, status);
            // Optimistic update
            setAlerts(alerts.map(a =>
                a.id === id ? { ...a, feedback_status: status, is_verified: true } : a
            ));
        } catch (err) {
            console.error(err);
        }
    };

    return (
        <div className="bg-slate-850 rounded-lg border border-slate-700 shadow-lg h-full flex flex-col">
            <div className="p-3 bg-slate-800 border-b border-slate-700">
                <h3 className="text-white font-semibold flex items-center gap-2">
                    <AlertTriangle size={18} className="text-amber-500" />
                    Recent Alerts
                </h3>
            </div>

            <div className="flex-1 overflow-y-auto p-2 space-y-2">
                {alerts.length === 0 ? (
                    <div className="text-slate-500 text-center text-sm mt-4">No active alerts</div>
                ) : (
                    alerts.map(alert => (
                        <div key={alert.id} className="bg-slate-800 p-3 rounded border border-slate-700 hover:border-slate-600 transition">
                            <div className="flex justify-between items-start mb-1">
                                <span className={`text-xs font-bold px-1.5 py-0.5 rounded ${alert.threat_level === 'CRITICAL' ? 'bg-red-500/20 text-red-500' :
                                        alert.threat_level === 'SUSPICIOUS' ? 'bg-amber-500/20 text-amber-500' :
                                            'bg-blue-500/20 text-blue-500'
                                    }`}>
                                    {alert.threat_level}
                                </span>
                                <span className="text-xs text-slate-500">
                                    {new Date(alert.timestamp).toLocaleTimeString()}
                                </span>
                            </div>
                            <p className="text-sm text-slate-300 mb-2">{alert.description}</p>

                            {!alert.is_verified ? (
                                <div className="flex gap-2">
                                    <button
                                        onClick={() => handleFeedback(alert.id, 'valid')}
                                        className="flex-1 bg-green-900/30 hover:bg-green-900/50 text-green-400 text-xs py-1 rounded flex justify-center items-center gap-1"
                                    >
                                        <Check size={12} /> Confirm
                                    </button>
                                    <button
                                        onClick={() => handleFeedback(alert.id, 'false_positive')}
                                        className="flex-1 bg-red-900/30 hover:bg-red-900/50 text-red-400 text-xs py-1 rounded flex justify-center items-center gap-1"
                                    >
                                        <X size={12} /> False
                                    </button>
                                </div>
                            ) : (
                                <div className="text-xs text-slate-500 italic">
                                    Verified: {alert.feedback_status}
                                </div>
                            )}
                        </div>
                    ))
                )}
            </div>
        </div>
    );
};

export default AlertsPanel;
