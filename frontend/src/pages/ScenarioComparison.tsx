import { useEffect, useState } from 'react';
import Card from '../components/Card';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { scenariosApi } from '../services/api';
import type { Scenario } from '../types';

const ScenarioComparison = () => {
  const [scenarios, setScenarios] = useState<Scenario[]>([]);
  const [selectedScenarios, setSelectedScenarios] = useState<number[]>([]);

  useEffect(() => {
    fetchScenarios();
  }, []);

  const fetchScenarios = async () => {
    try {
      const response = await scenariosApi.getAll();
      const scenariosWithResults = response.data.filter(s => s.results);
      setScenarios(scenariosWithResults);
    } catch (error) {
      console.error('Error fetching scenarios:', error);
    }
  };

  const toggleScenario = (id: number) => {
    setSelectedScenarios(prev =>
      prev.includes(id) ? prev.filter(s => s !== id) : [...prev, id]
    );
  };

  const comparisonData = scenarios
    .filter(s => selectedScenarios.includes(s.id))
    .map(s => ({
      name: s.name,
      'Unit Cost': s.results?.total_unit_cost || 0,
      'OEE (%)': (s.results?.oee_overall || 0) * 100,
      'Utilization (%)': s.results?.capacity_utilization || 0,
    }));

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-white">Scenario Comparison</h2>
        <p className="text-white/80">Compare multiple scenarios side by side</p>
      </div>

      <Card>
        <h3 className="text-lg font-bold text-gray-900 mb-4">Select Scenarios to Compare</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          {scenarios.map(scenario => (
            <button
              key={scenario.id}
              onClick={() => toggleScenario(scenario.id)}
              className={`p-4 rounded-lg border-2 transition-all text-left ${
                selectedScenarios.includes(scenario.id)
                  ? 'border-purple-500 bg-purple-50'
                  : 'border-gray-200 hover:border-gray-300'
              }`}
            >
              <p className="font-semibold text-gray-900">{scenario.name}</p>
              <p className="text-sm text-gray-600 mt-1">
                Cost: ${scenario.results?.total_unit_cost.toFixed(2)}
              </p>
            </button>
          ))}
        </div>
        {scenarios.length === 0 && (
          <p className="text-gray-500 text-center py-4">
            No scenarios with results available. Run simulations first.
          </p>
        )}
      </Card>

      {comparisonData.length > 0 && (
        <>
          <Card>
            <h3 className="text-xl font-bold text-gray-900 mb-6">Cost Comparison</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={comparisonData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="Unit Cost" fill="#8b5cf6" />
              </BarChart>
            </ResponsiveContainer>
          </Card>

          <Card>
            <h3 className="text-xl font-bold text-gray-900 mb-6">OEE & Utilization</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={comparisonData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis domain={[0, 100]} />
                <Tooltip />
                <Legend />
                <Bar dataKey="OEE (%)" fill="#06b6d4" />
                <Bar dataKey="Utilization (%)" fill="#ec4899" />
              </BarChart>
            </ResponsiveContainer>
          </Card>

          <Card>
            <h3 className="text-xl font-bold text-gray-900 mb-4">Detailed Comparison</h3>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b-2 border-gray-200">
                    <th className="text-left py-3 px-4 text-gray-600">Scenario</th>
                    <th className="text-right py-3 px-4 text-gray-600">Unit Cost</th>
                    <th className="text-right py-3 px-4 text-gray-600">OEE</th>
                    <th className="text-right py-3 px-4 text-gray-600">Utilization</th>
                    <th className="text-right py-3 px-4 text-gray-600">Throughput/Week</th>
                  </tr>
                </thead>
                <tbody>
                  {scenarios.filter(s => selectedScenarios.includes(s.id)).map(s => (
                    <tr key={s.id} className="border-b border-gray-100">
                      <td className="py-3 px-4 font-medium text-gray-900">{s.name}</td>
                      <td className="py-3 px-4 text-right">${s.results?.total_unit_cost.toFixed(2)}</td>
                      <td className="py-3 px-4 text-right">{((s.results?.oee_overall || 0) * 100).toFixed(1)}%</td>
                      <td className="py-3 px-4 text-right">{s.results?.capacity_utilization.toFixed(1)}%</td>
                      <td className="py-3 px-4 text-right">{s.results?.throughput_per_week.toFixed(0)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Card>
        </>
      )}
    </div>
  );
};

export default ScenarioComparison;
