import { useEffect, useState } from 'react';
import Card from '../components/Card';
import { Plus, Settings } from 'lucide-react';
import { workCentersApi } from '../services/api';
import type { WorkCenter } from '../types';

const WorkCenters = () => {
  const [workCenters, setWorkCenters] = useState<WorkCenter[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchWorkCenters();
  }, []);

  const fetchWorkCenters = async () => {
    try {
      const response = await workCentersApi.getAll();
      setWorkCenters(response.data);
    } catch (error) {
      console.error('Error fetching work centers:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-3xl font-bold text-white">Work Centers</h2>
          <p className="text-white/80">Manufacturing resource configuration</p>
        </div>
        <button className="bg-white text-purple-600 px-6 py-3 rounded-xl font-semibold flex items-center space-x-2 hover:shadow-lg transition-all">
          <Plus className="w-5 h-5" />
          <span>New Work Center</span>
        </button>
      </div>

      {loading ? (
        <Card>
          <p className="text-gray-600 text-center py-8">Loading work centers...</p>
        </Card>
      ) : workCenters.length === 0 ? (
        <Card>
          <div className="text-center py-12">
            <Settings className="w-16 h-16 text-gray-300 mx-auto mb-4" />
            <p className="text-gray-600 mb-4">No work centers configured</p>
            <button className="bg-gradient-to-r from-purple-500 to-indigo-600 text-white px-6 py-2 rounded-lg">
              Add your first work center
            </button>
          </div>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {workCenters.map((wc) => (
            <Card key={wc.id}>
              <div className="flex items-start space-x-4">
                <div className="w-12 h-12 bg-gradient-to-br from-purple-400 to-indigo-600 rounded-lg flex items-center justify-center flex-shrink-0">
                  <Settings className="w-6 h-6 text-white" />
                </div>
                <div className="flex-1">
                  <div className="flex justify-between items-start">
                    <div>
                      <p className="text-sm text-gray-500 font-mono">{wc.code}</p>
                      <h3 className="text-lg font-bold text-gray-900">{wc.name}</h3>
                    </div>
                  </div>
                  {wc.description && (
                    <p className="text-sm text-gray-600 mt-2">{wc.description}</p>
                  )}
                  <div className="mt-4 grid grid-cols-2 gap-3">
                    <div className="bg-blue-50 rounded-lg p-3">
                      <p className="text-xs text-gray-600">Labor Rate</p>
                      <p className="text-lg font-bold text-gray-900">${wc.labor_rate_per_hour}/hr</p>
                    </div>
                    <div className="bg-purple-50 rounded-lg p-3">
                      <p className="text-xs text-gray-600">Overhead</p>
                      <p className="text-lg font-bold text-gray-900">${wc.overhead_rate_per_hour}/hr</p>
                    </div>
                  </div>
                  <div className="mt-3 flex items-center space-x-2">
                    <div className="flex-1 bg-gray-200 rounded-full h-2">
                      <div
                        className="bg-green-500 h-2 rounded-full"
                        style={{ width: `${wc.availability_factor * 100}%` }}
                      />
                    </div>
                    <span className="text-sm text-gray-600">{(wc.availability_factor * 100).toFixed(0)}% available</span>
                  </div>
                </div>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
};

export default WorkCenters;
