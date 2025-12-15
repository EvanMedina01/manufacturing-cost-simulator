import { useEffect, useState } from 'react';
import Card from '../components/Card';
import { Plus, Edit, Trash2 } from 'lucide-react';
import { productsApi } from '../services/api';
import type { Product } from '../types';

const Products = () => {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    try {
      const response = await productsApi.getAll();
      setProducts(response.data);
    } catch (error) {
      console.error('Error fetching products:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-3xl font-bold text-white">Products</h2>
          <p className="text-white/80">Manage your product catalog</p>
        </div>
        <button className="bg-white text-purple-600 px-6 py-3 rounded-xl font-semibold flex items-center space-x-2 hover:shadow-lg transition-all">
          <Plus className="w-5 h-5" />
          <span>New Product</span>
        </button>
      </div>

      {loading ? (
        <Card>
          <p className="text-gray-600 text-center py-8">Loading products...</p>
        </Card>
      ) : products.length === 0 ? (
        <Card>
          <div className="text-center py-12">
            <p className="text-gray-600 mb-4">No products found</p>
            <button className="bg-gradient-to-r from-purple-500 to-indigo-600 text-white px-6 py-2 rounded-lg">
              Create your first product
            </button>
          </div>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {products.map((product) => (
            <Card key={product.id}>
              <div className="flex justify-between items-start mb-4">
                <div>
                  <p className="text-sm text-gray-500 font-mono">{product.code}</p>
                  <h3 className="text-lg font-bold text-gray-900">{product.name}</h3>
                </div>
                <div className="flex space-x-2">
                  <button className="p-2 text-gray-400 hover:text-purple-600 transition-colors">
                    <Edit className="w-4 h-4" />
                  </button>
                  <button className="p-2 text-gray-400 hover:text-red-600 transition-colors">
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
              {product.description && (
                <p className="text-sm text-gray-600 mb-3">{product.description}</p>
              )}
              <div className="flex items-center justify-between text-xs text-gray-500">
                <span>UoM: {product.unit_of_measure}</span>
                <span>{new Date(product.created_at).toLocaleDateString()}</span>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
};

export default Products;
