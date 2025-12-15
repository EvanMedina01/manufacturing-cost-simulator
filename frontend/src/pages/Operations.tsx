import { useEffect, useState } from 'react';
import Card from '../components/Card';
import { Plus, Activity } from 'lucide-react';
import { operationsApi } from '../services/api';
import type { Operation } from '../types';

const Operations = () => {
  const [operations, setOperations] = useState<Operation[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchOperations();
  }, []);

  const fetchOperations = async () => {
    try {
      const response = await operationsApi.getAll();
      setOperations(response.data);
    } catch (error) {
      console.error('Error fetching operations:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-3xl font-bold text-white">Operations</h2>
          <p className="text-white/80">Manufacturing process definitions</p>
        </div>
        <button className="bg-white text-purple-600 px-6 py-3 rounded-xl font-semibold flex items-center space-x-2 hover:shadow-lg transition-all">
          <Plus className="w-5 h-5" />
          <span>New Operation</span>
        </button>
      </div>

      {loading ? (
        <Card>
          <p className="text-gray-600 text-center py-8">Loading operations...</p>
        </Card>
      ) : operations.length === 0 ? (
        <Card>
          <div className="text-center py-12">
            <Activity className="w-16 h-16 text-gray-300 mx-auto mb-4" />
            <p className="text-gray-600 mb-4">No operations defined</p>
            <button className="bg-gradient-to-r from-purple-500 to-indigo-600 text-white px-6 py-2 rounded-lg">
              Create your first operation
            </button>
          </div>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {operations.map((op) => (
            <Card key={op.id}>
              <div className="flex items-start space-x-3 mb-4">
                <div className="w-10 h-10 bg-gradient-to-br from-orange-400 to-red-600 rounded-lg flex items-center justify-center flex-shrink-0">
                  <Activity className="w-5 h-5 text-white" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-mono">{op.code}</p>
                  <h3 className="text-base font-bold text-gray-900">{op.name}</h3>
                </div>
              </div>
              {op.description && (
                <p className="text-sm text-gray-600 mb-4">{op.description}</p>
              )}
              <div className="space-y-2">
                <div className="flex justify-between items-center text-sm">
                  <span className="text-gray-600">Standard Time</span>
                  <span className="font-semibold text-gray-900">{op.standard_time_minutes} min</span>
                </div>
                <div className="flex justify-between items-center text-sm">
                  <span className="text-gray-600">Setup Time</span>
                  <span className="font-semibold text-gray-900">{op.setup_time_minutes} min</span>
                </div>
                <div className="flex justify-between items-center text-sm">
                  <span className="text-gray-600">Scrap Rate</span>
                  <span className="font-semibold text-gray-900">{(op.scrap_rate * 100).toFixed(1)}%</span>
                </div>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
};

export default Operations;
