import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, BookOpen, Users, Lightbulb, ChevronRight, Radiation, Target } from 'lucide-react';

const Home = () => {
  const sectionCards = [
    {
      title: 'Rules',
      icon: Shield,
      description: 'Learn the laws that govern survival in the Zone',
      link: '/rules',
      color: 'from-red-900/30 to-red-800/30 border-red-600'
    },
    {
      title: 'Lore', 
      icon: BookOpen,
      description: 'Discover the dark history of the Exclusion Zone',
      link: '/lore',
      color: 'from-green-900/30 to-green-800/30 border-green-600'
    },
    {
      title: 'Community',
      icon: Users,
      description: 'Connect with fellow stalkers and survivors',
      link: '/community',
      color: 'from-blue-900/30 to-blue-800/30 border-blue-600'
    },
    {
      title: 'Tips',
      icon: Lightbulb,
      description: 'Essential survival guides for the Zone',
      link: '/tips',
      color: 'from-yellow-900/30 to-yellow-800/30 border-yellow-600'
    }
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section 
        className="relative h-screen bg-cover bg-center bg-no-repeat flex items-center justify-center"
        style={{
          backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.7)), url('https://images.unsplash.com/photo-1723580351672-2425be9b564e?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Njd8MHwxfHNlYXJjaHw0fHxhYmFuZG9uZWQlMjBsYW5kc2NhcGV8ZW58MHx8fHwxNzU2NTQzMDA5fDA&ixlib=rb-4.1.0&q=85')`
        }}
      >
        <div className="text-center max-w-4xl mx-auto px-4">
          <div className="mb-6 flex justify-center">
            <div className="bg-orange-600/20 p-4 rounded-full border border-orange-600">
              <Radiation className="h-12 w-12 text-orange-400" />
            </div>
          </div>
          
          <h1 className="text-5xl md:text-7xl font-bold mb-6 text-white tracking-wide">
            CHERNOBYL
            <span className="block text-orange-400 text-4xl md:text-6xl mt-2">SURVIVORS</span>
          </h1>
          
          <p className="text-xl md:text-2xl text-gray-300 mb-8 leading-relaxed">
            Enter the Exclusion Zone where <span className="text-orange-400">death</span> lurks behind every anomaly.
            <br />
            <span className="text-green-400">Organic roleplay</span> meets <span className="text-yellow-400">hardcore survival</span>.
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link 
              to="/rules"
              className="bg-orange-600 hover:bg-orange-700 text-black font-bold px-8 py-4 rounded-lg transition-all duration-300 transform hover:scale-105 flex items-center justify-center"
            >
              <Target className="mr-2 h-5 w-5" />
              Enter the Zone
            </Link>
            <Link 
              to="/community"
              className="bg-transparent border-2 border-green-600 hover:bg-green-600/20 text-green-400 font-bold px-8 py-4 rounded-lg transition-all duration-300 flex items-center justify-center"
            >
              <Users className="mr-2 h-5 w-5" />
              Join Stalkers
            </Link>
          </div>
        </div>
        
        {/* Atmospheric overlay */}
        <div className="absolute bottom-0 left-0 right-0 h-32 bg-gradient-to-t from-black to-transparent"></div>
      </section>

      {/* Secondary Sections */}
      <section className="py-20 bg-black">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-white mb-4">
              Navigate the <span className="text-orange-400">Zone</span>
            </h2>
            <p className="text-xl text-gray-400 max-w-3xl mx-auto">
              Every choice matters in the Exclusion Zone. Knowledge is survival, ignorance is death.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {sectionCards.map((card, index) => {
              const IconComponent = card.icon;
              return (
                <Link
                  key={index}
                  to={card.link}
                  className="group"
                >
                  <div className={`bg-gradient-to-br ${card.color} p-6 rounded-xl border-2 h-full transition-all duration-300 group-hover:scale-105 group-hover:shadow-2xl group-hover:shadow-orange-900/20`}>
                    <div className="flex items-center justify-between mb-4">
                      <IconComponent className="h-8 w-8 text-orange-400" />
                      <ChevronRight className="h-5 w-5 text-gray-400 group-hover:text-orange-400 transition-colors" />
                    </div>
                    
                    <h3 className="text-xl font-bold text-white mb-3">
                      {card.title}
                    </h3>
                    
                    <p className="text-gray-300 text-sm leading-relaxed">
                      {card.description}
                    </p>
                  </div>
                </Link>
              );
            })}
          </div>
        </div>
      </section>

      {/* Server Stats Section */}
      <section className="py-16 bg-zinc-900">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
            <div className="space-y-2">
              <div className="text-4xl font-bold text-orange-400">24/7</div>
              <div className="text-gray-300">Server Uptime</div>
            </div>
            <div className="space-y-2">
              <div className="text-4xl font-bold text-green-400">Organic</div>
              <div className="text-gray-300">Roleplay System</div>
            </div>
            <div className="space-y-2">
              <div className="text-4xl font-bold text-yellow-400">15+</div>
              <div className="text-gray-300">Minimum Age</div>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;