import React, { useState, useEffect } from 'react';
import { Lightbulb, Calendar, User, ChevronRight, Filter, Search } from 'lucide-react';
import { tipsService } from '../services/api';
import { useApi } from '../hooks/useApi';
import { LoadingPage, ErrorMessage, LoadingCard } from '../components/Loading';

const Tips = () => {
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [searchTerm, setSearchTerm] = useState('');

  // Get categories
  const { data: categories } = useApi(() => tipsService.getCategories(), []);
  
  // Get tips with filtering
  const { data: tips, loading, error, refetch } = useApi(() => {
    const params = {};
    if (selectedCategory !== 'All') {
      params.category = selectedCategory;
    }
    return tipsService.getTips(params);
  }, [selectedCategory]);

  // Filter tips by search term locally
  const filteredTips = tips?.filter(tip => 
    tip.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    tip.excerpt.toLowerCase().includes(searchTerm.toLowerCase())
  ) || [];

  // Categories for filter buttons
  const filterCategories = ['All', ...(categories || [])];

  if (loading && !tips) {
    return <LoadingPage message="Loading survival knowledge..." />;
  }

  return (
    <div className="min-h-screen bg-black">
      {/* Hero Banner */}
      <section 
        className="relative h-96 bg-cover bg-center bg-no-repeat flex items-center justify-center"
        style={{
          backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)), url('https://images.unsplash.com/photo-1700927450791-2b1c71f7a75b?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDJ8MHwxfHNlYXJjaHw0fHxzdGFsa2VyJTIwcG9zdC1hcG9jYWx5cHRpY3xlbnwwfHx8fDE3NTY1NDMwMDJ8MA&ixlib=rb-4.1.0&q=85')`
        }}
      >
        <div className="text-center max-w-4xl mx-auto px-4">
          <div className="mb-6 flex justify-center">
            <div className="bg-yellow-600/20 p-4 rounded-full border border-yellow-600">
              <Lightbulb className="h-12 w-12 text-yellow-400" />
            </div>
          </div>
          
          <h1 className="text-4xl md:text-6xl font-bold mb-4 text-white tracking-wide">
            SURVIVAL <span className="text-yellow-400">TIPS</span>
          </h1>
          
          <p className="text-xl text-gray-300 leading-relaxed">
            Essential knowledge for navigating the <span className="text-orange-400">Zone's</span> dangers
          </p>
        </div>
      </section>

      {/* Tips Content */}
      <section className="py-16 bg-black">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          
          {/* Filters Section */}
          <div className="mb-12">
            <div className="bg-zinc-900 rounded-xl border border-slate-600 p-6">
              <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between space-y-4 lg:space-y-0">
                
                {/* Search */}
                <div className="relative flex-1 lg:max-w-md">
                  <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                  <input
                    type="text"
                    placeholder="Search survival tips..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    className="w-full bg-zinc-800 border border-slate-600 rounded-lg pl-10 pr-4 py-2 text-white placeholder-gray-400 focus:outline-none focus:border-orange-600"
                  />
                </div>

                {/* Category Filter */}
                <div className="flex items-center space-x-4">
                  <div className="flex items-center space-x-2">
                    <Filter className="h-5 w-5 text-gray-400" />
                    <span className="text-gray-300">Filter:</span>
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {filterCategories.map((category) => (
                      <button
                        key={category}
                        onClick={() => setSelectedCategory(category)}
                        className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
                          selectedCategory === category
                            ? 'bg-orange-600 text-black'
                            : 'bg-zinc-800 text-gray-300 hover:bg-zinc-700'
                        }`}
                      >
                        {category}
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Tips Grid */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {loading ? (
              // Loading state
              Array.from({ length: 4 }).map((_, index) => (
                <LoadingCard key={index} />
              ))
            ) : error ? (
              <div className="col-span-full">
                <ErrorMessage error={error} onRetry={refetch} />
              </div>
            ) : (
              filteredTips.map((tip) => (
              <article key={tip.id} className="bg-zinc-900 rounded-xl border border-slate-600 overflow-hidden hover:border-orange-600 transition-colors group">
                
                {/* Tip Image */}
                <div className="relative h-48 bg-cover bg-center" style={{ backgroundImage: `url('${tip.thumbnail}')` }}>
                  <div className="absolute inset-0 bg-black/60"></div>
                  <div className="absolute top-4 left-4">
                    <span className="bg-orange-600 text-black px-3 py-1 rounded-full text-sm font-medium">
                      {tip.category}
                    </span>
                  </div>
                </div>

                {/* Tip Content */}
                <div className="p-6">
                  <h3 className="text-xl font-bold text-white mb-3 group-hover:text-orange-400 transition-colors">
                    {tip.title}
                  </h3>
                  
                  <p className="text-gray-300 mb-4 leading-relaxed">
                    {tip.excerpt}
                  </p>
                  
                  {/* Meta Information */}
                  <div className="flex items-center justify-between text-sm text-gray-400 mb-4">
                    <div className="flex items-center space-x-4">
                      <div className="flex items-center space-x-1">
                        <User className="h-4 w-4" />
                        <span>{tip.author}</span>
                      </div>
                      <div className="flex items-center space-x-1">
                        <Calendar className="h-4 w-4" />
                        <span>{new Date(tip.date).toLocaleDateString()}</span>
                      </div>
                    </div>
                  </div>
                  
                  {/* Read More Button */}
                  <button className="flex items-center text-orange-400 hover:text-orange-300 font-medium transition-colors group">
                    Read Full Guide
                    <ChevronRight className="ml-1 h-4 w-4 group-hover:translate-x-1 transition-transform" />
                  </button>
                </div>
              </article>
              ))
            )}
          </div>

          {/* No Results */}
          {filteredTips.length === 0 && (
            <div className="text-center py-16">
              <div className="mb-6 flex justify-center">
                <div className="bg-gray-600/20 p-4 rounded-full border border-gray-600">
                  <Search className="h-12 w-12 text-gray-400" />
                </div>
              </div>
              <h3 className="text-2xl font-bold text-white mb-4">No Tips Found</h3>
              <p className="text-gray-400">
                Try adjusting your search terms or category filter to find what you're looking for.
              </p>
            </div>
          )}

          {/* Call to Action */}
          <div className="mt-16 bg-gradient-to-r from-orange-900/30 to-yellow-900/30 border-2 border-orange-600 rounded-xl p-8 text-center">
            <h3 className="text-2xl font-bold text-white mb-4">
              Have a Survival Tip to Share?
            </h3>
            <p className="text-gray-300 mb-6 max-w-2xl mx-auto">
              Your experience in the Zone could save another stalker's life. Join our community 
              and share your hard-earned knowledge with fellow survivors.
            </p>
            <button className="bg-orange-600 hover:bg-orange-700 text-black font-bold px-8 py-3 rounded-lg transition-colors">
              Submit Your Tip
            </button>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Tips;