import React, { useEffect, useState } from 'react';
import Plot from 'react-plotly.js';
import { getHeatmap } from '../services/api';

const Heatmap = () => {
    const [data, setData] = useState(null);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const res = await getHeatmap();
                setData(res.data);
            } catch (err) {
                console.error(err);
            }
        };
        fetchData();
    }, []);

    if (!data) return <div className="h-full flex items-center justify-center text-slate-500">Loading Heatmap...</div>;

    return (
        <div className="bg-slate-850 rounded-lg border border-slate-700 shadow-lg h-full p-2 flex flex-col">
            <h3 className="text-white text-sm font-semibold mb-2 px-2">Activity Heatmap</h3>
            <div className="flex-1 w-full h-full min-h-[200px]">
                <Plot
                    data={[
                        {
                            z: data.z,
                            x: data.x,
                            y: data.y,
                            type: 'heatmap',
                            colorscale: 'Viridis'
                        }
                    ]}
                    layout={{
                        autosize: true,
                        margin: { l: 40, r: 20, t: 10, b: 30 },
                        paper_bgcolor: 'rgba(0,0,0,0)',
                        plot_bgcolor: 'rgba(0,0,0,0)',
                        font: { color: '#94a3b8' },
                        xaxis: { fixedrange: true },
                        yaxis: { fixedrange: true }
                    }}
                    useResizeHandler={true}
                    style={{ width: '100%', height: '100%' }}
                    config={{ displayModeBar: false }}
                />
            </div>
        </div>
    );
};

export default Heatmap;
