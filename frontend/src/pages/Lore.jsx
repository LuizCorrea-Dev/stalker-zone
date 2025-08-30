import React from 'react';
import { BookOpen, Calendar, MapPin, Zap } from 'lucide-react';
import { loreService } from '../services/api';
import { useApi } from '../hooks/useApi';
import { LoadingPage, ErrorMessage } from '../components/Loading';

const Lore = () => {
  const { data: loreChapters, loading, error, refetch } = useApi(() => loreService.getLore());

  if (loading) {
    return <LoadingPage message="Loading Zone chronicles..." />;
  }

  if (error) {
    return (
      <div className="min-h-screen bg-black p-8">
        <ErrorMessage error={error} onRetry={refetch} />
      </div>
    );
  }

  if (!loreChapters || loreChapters.length === 0) {
    return (
      <div className="min-h-screen bg-black p-8">
        <ErrorMessage error="No lore chapters found" />
      </div>
    );
  }
  return (
    <div className="min-h-screen bg-black">
      {/* Hero Banner */}
      <section 
        className="relative h-96 bg-cover bg-center bg-no-repeat flex items-center justify-center"
        style={{
          backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)), url('https://images.unsplash.com/photo-1640657104953-21641703475e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Njd8MHwxfHNlYXJjaHwyfHxhYmFuZG9uZWQlMjBsYW5kc2NhcGV8ZW58MHx8fHwxNzU2NTQzMDA5fDA&ixlib=rb-4.1.0&q=85')`
        }}
      >
        <div className="text-center max-w-4xl mx-auto px-4">
          <div className="mb-6 flex justify-center">
            <div className="bg-green-600/20 p-4 rounded-full border border-green-600">
              <BookOpen className="h-12 w-12 text-green-400" />
            </div>
          </div>
          
          <h1 className="text-4xl md:text-6xl font-bold mb-4 text-white tracking-wide">
            ZONE <span className="text-green-400">LORE</span>
          </h1>
          
          <p className="text-xl text-gray-300 leading-relaxed">
            Uncover the dark history of the <span className="text-orange-400">Exclusion Zone</span>
          </p>
        </div>
      </section>

      {/* Lore Content */}
      <section className="py-16 bg-black">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
          
          {/* Header */}
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
              {mockLoreContent.title}
            </h2>
            <p className="text-lg text-green-400 font-medium mb-8">
              {mockLoreContent.subtitle}
            </p>
            
            {/* Timeline Header */}
            <div className="flex justify-center items-center space-x-8 text-sm text-gray-400">
              <div className="flex items-center space-x-2">
                <Calendar className="h-4 w-4" />
                <span>1986 - Present</span>
              </div>
              <div className="flex items-center space-x-2">
                <MapPin className="h-4 w-4" />
                <span>Chernobyl Exclusion Zone</span>
              </div>
            </div>
          </div>

          {/* Lore Timeline */}
          <div className="relative">
            {/* Timeline Line */}
            <div className="absolute left-8 top-0 bottom-0 w-0.5 bg-gradient-to-b from-green-600 via-orange-600 to-red-600"></div>
            
            <div className="space-y-16">
              {mockLoreContent.content.map((chapter, index) => (
                <div key={chapter.id} className="relative flex items-start space-x-8">
                  
                  {/* Timeline Dot */}
                  <div className="relative z-10 bg-orange-600 rounded-full p-2 flex-shrink-0">
                    <Zap className="h-4 w-4 text-black" />
                  </div>
                  
                  {/* Content Card */}
                  <div className="flex-1 bg-zinc-900 rounded-xl border border-slate-600 overflow-hidden">
                    
                    {/* Chapter Header */}
                    <div className="bg-gradient-to-r from-slate-800 to-zinc-800 p-6 border-b border-slate-600">
                      <h3 className="text-2xl font-bold text-white mb-2">
                        {chapter.title}
                      </h3>
                      <div className="text-sm text-gray-400 italic">
                        {chapter.imageDescription}
                      </div>
                    </div>
                    
                    {/* Chapter Content */}
                    <div className="p-6">
                      <p className="text-gray-300 text-lg leading-relaxed">
                        {chapter.text}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Final Warning */}
          <div className="mt-20 bg-gradient-to-r from-orange-900/30 to-red-900/30 border-2 border-orange-600 rounded-xl p-8">
            <div className="text-center">
              <h3 className="text-3xl font-bold text-orange-400 mb-4">
                Remember, Stalker...
              </h3>
              <p className="text-gray-300 text-xl leading-relaxed">
                The Zone's history is written in the blood of those who underestimated its power. 
                Every anomaly, every mutant, every strange phenomenon has its roots in these dark events. 
                <span className="text-red-400"> The Zone does not forgive. The Zone does not forget.</span>
              </p>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Lore;