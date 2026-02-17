import React, { useRef, useState } from 'react';
import { Camera, Upload } from 'lucide-react';
import { uploadVideo } from '../services/api';

const LiveFeed = () => {
    const [mode, setMode] = useState('live'); // 'live' or 'upload'
    const [uploading, setUploading] = useState(false);
    const [feedVersion, setFeedVersion] = useState(Date.now()); // To force img refresh
    const [isStreaming, setIsStreaming] = useState(false); // Default to off to prevent overuse
    const fileInputRef = useRef(null);

    const handleFileUpload = async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        const formData = new FormData();
        formData.append('file', file);

        setUploading(true);
        try {
            await uploadVideo(formData);
            alert('Video uploaded successfully. Analysis started.');
            setMode('live'); // Switch back to view the feed
            setIsStreaming(true); // Auto start streaming on upload
            setFeedVersion(Date.now()); // Refresh image source
        } catch (error) {
            console.error(error);
            const msg = error.response?.data?.error || 'Upload failed';
            alert(`Error: ${msg}`);
        } finally {
            setUploading(false);
        }
    };

    const handleSwitchToLive = async () => {
        setMode('live');
        try {
            // Call backend to reset source
            await fetch('/api/video/reset', { method: 'POST' });
            setFeedVersion(Date.now());
            setIsStreaming(true); // Auto start when switching to live
        } catch (err) {
            console.error("Failed to reset feed", err);
        }
    };

    const toggleStream = async () => {
        try {
            if (isStreaming) {
                // Stop the camera
                await fetch('/api/video/stop', { method: 'POST' });
                setIsStreaming(false);
            } else {
                // Start the camera
                await fetch('/api/video/start', { method: 'POST' });
                setIsStreaming(true);
                // Slight delay to allow camera to initialize before requesting feed
                setTimeout(() => setFeedVersion(Date.now()), 500);
            }
        } catch (error) {
            console.error("Failed to toggle stream:", error);
            alert("Failed to toggle camera. Check backend connection.");
        }
    };

    return (
        <div className="bg-slate-850 rounded-lg border border-slate-700 overflow-hidden shadow-lg h-full flex flex-col">
            <div className="p-3 bg-slate-800 border-b border-slate-700 flex justify-between items-center">
                <h3 className="text-white font-semibold flex items-center gap-2">
                    <Camera size={18} className="text-blue-400" />
                    Live Surveillance Feed
                </h3>
                <div className="flex space-x-2 text-xs">
                    {mode === 'live' && (
                        <button
                            onClick={toggleStream}
                            className={`px-3 py-1 rounded font-medium ${isStreaming ? 'bg-red-600 hover:bg-red-500' : 'bg-green-600 hover:bg-green-500'} text-white transition`}
                        >
                            {isStreaming ? 'Stop Camera' : 'Start Camera'}
                        </button>
                    )}
                    <button
                        onClick={handleSwitchToLive}
                        className={`px-2 py-1 rounded ${mode === 'live' ? 'bg-blue-600' : 'bg-slate-700 hover:bg-slate-600'}`}
                    >
                        Live Cam
                    </button>
                    <button
                        onClick={() => setMode('upload')}
                        className={`px-2 py-1 rounded ${mode === 'upload' ? 'bg-blue-600' : 'bg-slate-700 hover:bg-slate-600'}`}
                    >
                        Upload Video
                    </button>
                </div>
            </div>

            <div className="flex-1 bg-black relative flex items-center justify-center">
                {mode === 'live' ? (
                    isStreaming ? (
                        <img
                            src={`/api/video/feed?v=${feedVersion}`}
                            alt="Live Stream"
                            className="w-full h-full object-contain"
                            onError={(e) => {
                                e.target.onerror = null;
                                e.target.src = "https://placehold.co/640x480/000000/FFF?text=No+Signal";
                            }}
                        />
                    ) : (
                        <div className="text-center text-slate-500">
                            <Camera size={64} className="mx-auto mb-4 opacity-50" />
                            <p>Camera is turned off</p>
                            <button onClick={toggleStream} className="mt-4 text-blue-400 hover:text-blue-300 underline">
                                Turn On
                            </button>
                        </div>
                    )
                ) : (
                    <div className="text-center p-6">
                        <Upload size={48} className="mx-auto text-slate-500 mb-2" />
                        <p className="text-slate-400 mb-4">Upload recorded footage for analysis</p>
                        <input
                            type="file"
                            ref={fileInputRef}
                            onChange={handleFileUpload}
                            className="hidden"
                            accept="video/*"
                        />
                        <button
                            onClick={() => fileInputRef.current.click()}
                            disabled={uploading}
                            className="bg-blue-600 hover:bg-blue-500 text-white px-4 py-2 rounded transition"
                        >
                            {uploading ? 'Uploading...' : 'Select File'}
                        </button>
                    </div>
                )}

                {isStreaming && mode === 'live' && (
                    <div className="absolute top-2 right-2 bg-red-600 text-white text-xs px-2 py-1 rounded animate-pulse">
                        REC
                    </div>
                )}
            </div>
        </div>
    );
};

export default LiveFeed;
