import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import Card from '../components/Card';
import { Package, Settings, Activity, FileText, TrendingUp, DollarSign } from 'lucide-react';
import { productsApi, workCentersApi, operationsApi, scenariosApi } from '../services/api';

const Dashboard = () => {
  const [stats, setStats] = useState({
    products: 0,
    workCenters: 0,
    operations: 0,
    scenarios: 0,
  });

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const [products, workCenters, operations, scenarios] = await Promise.all([
          productsApi.getAll(),
          workCentersApi.getAll(),
          operationsApi.getAll(),
          scenariosApi.getAll(),
        ]);

        setStats({
          products: products.data.length,
          workCenters: workCenters.data.length,
          operations: operations.data.length,
          scenarios: scenarios.data.length,
        });
      } catch (error) {
        console.error('Error fetching stats:', error);
      }
    };

    fetchStats();
  }, []);

  const statCards = [
    {
      title: 'Products',
      value: stats.products,
      icon: Package,
      color: 'from-blue-500 to-cyan-500',
      link: '/products',
    },
    {
      title: 'Work Centers',
      value: stats.workCenters,
      icon: Settings,
      color: 'from-purple-500 to-pink-500',
      link: '/work-centers',
    },
    {
      title: 'Operations',
      value: stats.operations,
      icon: Activity,
      color: 'from-orange-500 to-red-500',
      link: '/operations',
    },
    {
      title: 'Scenarios',
      value: stats.scenarios,
      icon: FileText,
      color: 'from-green-500 to-teal-500',
      link: '/scenarios',
    },
  ];

  const quickActions = [
    {
      title: 'Create New Product',
      description: 'Define a new product with BOM and routing',
      icon: Package,
      link: '/products',
      color: 'from-blue-500 to-cyan-500',
    },
    {
      title: 'Run Scenario',
      description: 'Simulate costs and capacity for production',
      icon: TrendingUp,
      link: '/scenarios',
      color: 'from-purple-500 to-pink-500',
    },
    {
      title: 'Cost Analysis',
      description: 'Compare scenarios and analyze KPIs',
      icon: DollarSign,
      link: '/scenarios/compare',
      color: 'from-green-500 to-teal-500',
    },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-4xl font-bold text-white mb-2">Welcome Back</h2>
        <p className="text-white/80 text-lg">Manufacturing operations command center</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {statCards.map((stat) => {
          const Icon = stat.icon;
          return (
            <Link key={stat.title} to={stat.link}>
              <Card className="cursor-pointer">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-600">{stat.title}</p>
                    <p className="text-3xl font-bold text-gray-900 mt-2">{stat.value}</p>
                  </div>
                  <div className={`w-16 h-16 bg-gradient-to-br ${stat.color} rounded-xl flex items-center justify-center`}>
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                </div>
              </Card>
            </Link>
          );
        })}
      </div>

      <div>
        <h3 className="text-2xl font-bold text-white mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {quickActions.map((action) => {
            const Icon = action.icon;
            return (
              <Link key={action.title} to={action.link}>
                <Card className="cursor-pointer h-full">
                  <div className={`w-12 h-12 bg-gradient-to-br ${action.color} rounded-lg flex items-center justify-center mb-4`}>
                    <Icon className="w-6 h-6 text-white" />
                  </div>
                  <h4 className="text-lg font-semibold text-gray-900 mb-2">{action.title}</h4>
                  <p className="text-sm text-gray-600">{action.description}</p>
                </Card>
              </Link>
            );
          })}
        </div>
      </div>

      <Card>
        <h3 className="text-xl font-bold text-gray-900 mb-4">Getting Started</h3>
        <div className="space-y-3">
          <div className="flex items-start space-x-3">
            <div className="w-6 h-6 bg-purple-500 rounded-full flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
              1
            </div>
            <div>
              <p className="font-medium text-gray-900">Define your products</p>
              <p className="text-sm text-gray-600">Create products with Bill of Materials and component costs</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-6 h-6 bg-purple-500 rounded-full flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
              2
            </div>
            <div>
              <p className="font-medium text-gray-900">Set up work centers and operations</p>
              <p className="text-sm text-gray-600">Configure manufacturing operations with standard times and rates</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-6 h-6 bg-purple-500 rounded-full flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
              3
            </div>
            <div>
              <p className="font-medium text-gray-900">Create routing sequences</p>
              <p className="text-sm text-gray-600">Link operations to products in the correct order</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-6 h-6 bg-purple-500 rounded-full flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
              4
            </div>
            <div>
              <p className="font-medium text-gray-900">Run simulations</p>
              <p className="text-sm text-gray-600">Create scenarios to analyze costs, capacity, and KPIs</p>
            </div>
          </div>
        </div>
      </Card>
    </div>
  );
};

export default Dashboard;
