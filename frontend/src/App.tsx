import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import Products from './pages/Products';
import WorkCenters from './pages/WorkCenters';
import Operations from './pages/Operations';
import Scenarios from './pages/Scenarios';
import ScenarioDetail from './pages/ScenarioDetail';
import ScenarioComparison from './pages/ScenarioComparison';

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/products" element={<Products />} />
          <Route path="/work-centers" element={<WorkCenters />} />
          <Route path="/operations" element={<Operations />} />
          <Route path="/scenarios" element={<Scenarios />} />
          <Route path="/scenarios/:id" element={<ScenarioDetail />} />
          <Route path="/scenarios/compare" element={<ScenarioComparison />} />
        </Routes>
      </Layout>
    </Router>
  );
}

export default App;
