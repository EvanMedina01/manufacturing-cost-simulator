import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import Card from '../components/Card';
import { Plus, Play, FileText } from 'lucide-react';
import { scenariosApi } from '../services/api';
import type { Scenario } from '../types';

const Scenarios = () => {
  const [scenarios, setScenarios] = useState<Scenario[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchScenarios();
  }, []);

  const fetchScenarios = async () => {
    try {
      const response = await scenariosApi.getAll();
      setScenarios(response.data);
    } catch (error) {
      console.error('Error fetching scenarios:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSimulate = async (id: number) => {
    try {
      await scenariosApi.simulate(id);
      fetchScenarios();
    } catch (error) {
      console.error('Error simulating scenario:', error);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-3xl font-bold text-white">Scenarios</h2>
          <p className="text-white/80">Production simulations and analysis</p>
        </div>
        <div className="flex space-x-3">
          <Link to="/scenarios/compare">
            <button className="bg-white/20 backdrop-blur text-white px-6 py-3 rounded-xl font-semibold hover:bg-white/30 transition-all">
              Compare
            </button>
          </Link>
          <button className="bg-white text-purple-600 px-6 py-3 rounded-xl font-semibold flex items-center space-x-2 hover:shadow-lg transition-all">
            <Plus className="w-5 h-5" />
            <span>New Scenario</span>
          </button>
        </div>
      </div>

      {loading ? (
        <Card>
          <p className="text-gray-600 text-center py-8">Loading scenarios...</p>
        </Card>
      ) : scenarios.length === 0 ? (
        <Card>
          <div className="text-center py-12">
            <FileText className="w-16 h-16 text-gray-300 mx-auto mb-4" />
            <p className="text-gray-600 mb-4">No scenarios created</p>
            <button className="bg-gradient-to-r from-purple-500 to-indigo-600 text-white px-6 py-2 rounded-lg">
              Create your first scenario
            </button>
          </div>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {scenarios.map((scenario) => (
            <Card key={scenario.id}>
              <div className="flex justify-between items-start mb-4">
                <div className="flex-1">
                  <h3 className="text-xl font-bold text-gray-900">{scenario.name}</h3>
                  {scenario.description && (
                    <p className="text-sm text-gray-600 mt-1">{scenario.description}</p>
                  )}
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3 mb-4">
                <div className="bg-blue-50 rounded-lg p-3">
                  <p className="text-xs text-gray-600">Demand</p>
                  <p className="text-lg font-bold text-gray-900">{scenario.demand_quantity}</p>
                </div>
                <div className="bg-purple-50 rounded-lg p-3">
                  <p className="text-xs text-gray-600">Lot Size</p>
                  <p className="text-lg font-bold text-gray-900">{scenario.lot_size}</p>
                </div>
              </div>

              {scenario.results && (
                <div className="bg-green-50 rounded-lg p-4 mb-4">
                  <div className="grid grid-cols-2 gap-3">
                    <div>
                      <p className="text-xs text-gray-600">Unit Cost</p>
                      <p className="text-lg font-bold text-gray-900">
                        ${scenario.results.total_unit_cost.toFixed(2)}
                      </p>
                    </div>
                    <div>
                      <p className="text-xs text-gray-600">OEE</p>
                      <p className="text-lg font-bold text-gray-900">
                        {(scenario.results.oee_overall * 100).toFixed(1)}%
                      </p>
                    </div>
                  </div>
                </div>
              )}

              <div className="flex space-x-2">
                <button
                  onClick={() => handleSimulate(scenario.id)}
                  className="flex-1 bg-gradient-to-r from-purple-500 to-indigo-600 text-white px-4 py-2 rounded-lg flex items-center justify-center space-x-2 hover:shadow-lg transition-all"
                >
                  <Play className="w-4 h-4" />
                  <span>Simulate</span>
                </button>
                <Link to={`/scenarios/${scenario.id}`} className="flex-1">
                  <button className="w-full border-2 border-purple-500 text-purple-600 px-4 py-2 rounded-lg hover:bg-purple-50 transition-all">
                    View Details
                  </button>
                </Link>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
};

export default Scenarios;
