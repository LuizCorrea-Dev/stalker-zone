import React from 'react';
import { Shield, AlertTriangle, Users, Gavel, Target } from 'lucide-react';
import { rulesService } from '../services/api';
import { useApi } from '../hooks/useApi';
import { LoadingPage, ErrorMessage } from '../components/Loading';

const Rules = () => {
  const { data: serverRules, loading, error, refetch } = useApi(() => rulesService.getRules());

  if (loading) {
    return <LoadingPage message="Loading server rules..." />;
  }

  if (error) {
    return (
      <div className="min-h-screen bg-black p-8">
        <ErrorMessage error={error} onRetry={refetch} />
      </div>
    );
  }

  if (!serverRules) {
    return (
      <div className="min-h-screen bg-black p-8">
        <ErrorMessage error="No server rules found" />
      </div>
    );
  }
  const getSectionIcon = (index) => {
    const icons = [Users, Target, AlertTriangle, Gavel, Shield];
    const IconComponent = icons[index] || Shield;
    return <IconComponent className="h-6 w-6" />;
  };

  return (
    <div className="min-h-screen bg-black">
      {/* Hero Banner */}
      <section 
        className="relative h-96 bg-cover bg-center bg-no-repeat flex items-center justify-center"
        style={{
          backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)), url('https://images.unsplash.com/photo-1576258405325-6ae2a1e8dbcd?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDQ2NDJ8MHwxfHNlYXJjaHwzfHxzdGFsa2VyJTIwcG9zdC1hcG9jYWx5cHRpY3xlbnwwfHx8fDE3NTY1NDMwMDJ8MA&ixlib=rb-4.1.0&q=85')`
        }}
      >
        <div className="text-center max-w-4xl mx-auto px-4">
          <div className="mb-6 flex justify-center">
            <div className="bg-red-600/20 p-4 rounded-full border border-red-600">
              <Shield className="h-12 w-12 text-red-400" />
            </div>
          </div>
          
          <h1 className="text-4xl md:text-6xl font-bold mb-4 text-white tracking-wide">
            SERVER <span className="text-red-400">RULES</span>
          </h1>
          
          <p className="text-xl text-gray-300 leading-relaxed">
            The laws that govern survival in the <span className="text-orange-400">Exclusion Zone</span>
          </p>
        </div>
      </section>

      {/* Rules Content */}
      <section className="py-16 bg-black">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          
          {/* Header */}
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
              {mockServerRules.title}
            </h2>
            <p className="text-lg text-orange-400 font-medium">
              {mockServerRules.subtitle}
            </p>
          </div>

          {/* Rules Sections */}
          <div className="space-y-12">
            {mockServerRules.sections.map((section, index) => (
              <div key={section.id} className="bg-zinc-900 rounded-xl border border-slate-600 overflow-hidden">
                
                {/* Section Header */}
                <div className="bg-gradient-to-r from-slate-800 to-zinc-800 p-6 border-b border-slate-600">
                  <div className="flex items-center space-x-4">
                    <div className="bg-orange-600/20 p-3 rounded-lg border border-orange-600">
                      {getSectionIcon(index)}
                    </div>
                    <div>
                      <h3 className="text-2xl font-bold text-white">
                        {section.id}. {section.title}
                      </h3>
                      <p className="text-gray-300 mt-2 leading-relaxed">
                        {section.description}
                      </p>
                    </div>
                  </div>
                </div>

                {/* Section Content */}
                {section.rules.length > 0 && (
                  <div className="p-6">
                    <ul className="space-y-4">
                      {section.rules.map((rule, ruleIndex) => (
                        <li key={ruleIndex} className="flex items-start space-x-3">
                          <div className="bg-orange-600 rounded-full p-1 mt-1 flex-shrink-0">
                            <div className="w-2 h-2 bg-white rounded-full"></div>
                          </div>
                          <p className="text-gray-300 leading-relaxed">
                            {rule}
                          </p>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            ))}
          </div>

          {/* Warning Box */}
          <div className="mt-16 bg-gradient-to-r from-red-900/30 to-orange-900/30 border-2 border-red-600 rounded-xl p-8">
            <div className="flex items-start space-x-4">
              <AlertTriangle className="h-8 w-8 text-red-400 flex-shrink-0 mt-1" />
              <div>
                <h3 className="text-2xl font-bold text-red-400 mb-4">
                  Zone Warning
                </h3>
                <p className="text-gray-300 text-lg leading-relaxed">
                  Violation of these rules will result in consequences ranging from warnings to permanent 
                  exile from the Zone. The administrators' word is final. Remember: in the Zone, 
                  <span className="text-orange-400"> ignorance is not an excuse</span> - it's a death sentence.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Rules;