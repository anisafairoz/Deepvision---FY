import React from 'react';
import LiveFeed from './LiveFeed';
import AlertsPanel from './AlertsPanel';
import Heatmap from './Heatmap';
import Reports from './Reports';

const Dashboard = () => {
    return (
        <div className="h-[calc(100vh-80px)] grid grid-cols-12 grid-rows-12 gap-4">
            {/* Top Left: Live Feed (Large) */}
            <div className="col-span-8 row-span-8">
                <LiveFeed />
            </div>

            {/* Right: Alerts Panel (Full Height) */}
            <div className="col-span-4 row-span-12">
                <AlertsPanel />
            </div>

            {/* Bottom Left: Heatmap */}
            <div className="col-span-4 row-span-4">
                <Heatmap />
            </div>

            {/* Bottom Center: Reports/Stats */}
            <div className="col-span-4 row-span-4">
                <div className="bg-slate-850 rounded-lg border border-slate-700 shadow-lg h-full p-4 flex flex-col">
                    <h3 className="text-white text-sm font-semibold mb-3">System Overview</h3>
                    <Reports />
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
