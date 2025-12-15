import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import Card from '../components/Card';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { scenariosApi } from '../services/api';
import type { Scenario } from '../types';

const ScenarioDetail = () => {
  const { id } = useParams<{ id: string }>();
  const [scenario, setScenario] = useState<Scenario | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (id) {
      fetchScenario(parseInt(id));
    }
  }, [id]);

  const fetchScenario = async (scenarioId: number) => {
    try {
      const response = await scenariosApi.getById(scenarioId);
      setScenario(response.data);
    } catch (error) {
      console.error('Error fetching scenario:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <Card>
        <p className="text-gray-600 text-center py-8">Loading scenario...</p>
      </Card>
    );
  }

  if (!scenario) {
    return (
      <Card>
        <p className="text-gray-600 text-center py-8">Scenario not found</p>
      </Card>
    );
  }

  const results = scenario.results;
  const COLORS = ['#8b5cf6', '#ec4899', '#06b6d4'];

  const costData = results ? [
    { name: 'Material', value: results.material_cost },
    { name: 'Labor', value: results.labor_cost },
    { name: 'Overhead', value: results.overhead_cost },
  ] : [];

  const oeeData = results ? [
    { name: 'Availability', value: results.oee_availability * 100 },
    { name: 'Performance', value: results.oee_performance * 100 },
    { name: 'Quality', value: results.oee_quality * 100 },
  ] : [];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-white">{scenario.name}</h2>
        <p className="text-white/80">{scenario.description || 'Scenario analysis'}</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card>
          <p className="text-sm text-gray-600 mb-1">Demand Quantity</p>
          <p className="text-3xl font-bold text-gray-900">{scenario.demand_quantity}</p>
        </Card>
        <Card>
          <p className="text-sm text-gray-600 mb-1">Lot Size</p>
          <p className="text-3xl font-bold text-gray-900">{scenario.lot_size}</p>
        </Card>
        {results && (
          <Card>
            <p className="text-sm text-gray-600 mb-1">Total Unit Cost</p>
            <p className="text-3xl font-bold text-green-600">${results.total_unit_cost.toFixed(2)}</p>
          </Card>
        )}
      </div>

      {results && (
        <>
          <Card>
            <h3 className="text-xl font-bold text-gray-900 mb-6">Cost Breakdown</h3>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={costData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={(entry) => `${entry.name}: $${entry.value.toFixed(2)}`}
                  outerRadius={100}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {costData.map((_, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip formatter={(value: number) => `$${value.toFixed(2)}`} />
              </PieChart>
            </ResponsiveContainer>
          </Card>

          <Card>
            <h3 className="text-xl font-bold text-gray-900 mb-6">OEE Metrics</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={oeeData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis domain={[0, 100]} />
                <Tooltip formatter={(value: number) => `${value.toFixed(1)}%`} />
                <Legend />
                <Bar dataKey="value" fill="#8b5cf6" name="Percentage (%)" />
              </BarChart>
            </ResponsiveContainer>
            <div className="mt-4 text-center">
              <p className="text-sm text-gray-600">Overall OEE</p>
              <p className="text-3xl font-bold text-purple-600">{(results.oee_overall * 100).toFixed(1)}%</p>
            </div>
          </Card>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <Card>
              <h3 className="text-lg font-bold text-gray-900 mb-4">Production Metrics</h3>
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-gray-600">Cycle Time</span>
                  <span className="font-semibold">{results.total_cycle_time_minutes.toFixed(1)} min</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Setup Time</span>
                  <span className="font-semibold">{results.total_setup_time_minutes.toFixed(1)} min</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Total Time</span>
                  <span className="font-semibold">{results.total_production_time_minutes.toFixed(1)} min</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Expected Good Units</span>
                  <span className="font-semibold">{results.expected_good_units.toFixed(0)}</span>
                </div>
              </div>
            </Card>

            <Card>
              <h3 className="text-lg font-bold text-gray-900 mb-4">Capacity Analysis</h3>
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-gray-600">Capacity Utilization</span>
                  <span className="font-semibold">{results.capacity_utilization.toFixed(1)}%</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Throughput/Week</span>
                  <span className="font-semibold">{results.throughput_per_week.toFixed(0)} units</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Material Cost</span>
                  <span className="font-semibold">${results.material_cost.toFixed(2)}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Labor Cost</span>
                  <span className="font-semibold">${results.labor_cost.toFixed(2)}</span>
                </div>
              </div>
            </Card>
          </div>
        </>
      )}

      {!results && (
        <Card>
          <div className="text-center py-8">
            <p className="text-gray-600 mb-4">This scenario has not been simulated yet</p>
            <button className="bg-gradient-to-r from-purple-500 to-indigo-600 text-white px-6 py-2 rounded-lg">
              Run Simulation
            </button>
          </div>
        </Card>
      )}
    </div>
  );
};

export default ScenarioDetail;
