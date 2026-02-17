import React from 'react';
import { Shield, LogOut } from 'lucide-react';

const Navbar = ({ onLogout }) => {
    return (
        <nav className="bg-slate-850 border-b border-slate-800 p-4 flex justify-between items-center">
            <div className="flex items-center space-x-2 text-blue-500">
                <Shield size={28} />
                <span className="text-xl font-bold tracking-wider text-white">DeepVision</span>
            </div>
            <div className="flex items-center space-x-6">
                <span className="text-sm text-slate-400">Security Operations Center</span>
                <button
                    onClick={onLogout}
                    className="flex items-center space-x-1 text-slate-300 hover:text-red-400 transition-colors"
                >
                    <LogOut size={18} />
                    <span>Logout</span>
                </button>
            </div>
        </nav>
    );
};

export default Navbar;
