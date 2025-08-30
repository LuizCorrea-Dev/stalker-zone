import React from 'react';
import { Skull, RadioIcon, Shield } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-zinc-900 border-t-2 border-slate-600 mt-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          {/* Server Info */}
          <div className="space-y-4">
            <div className="flex items-center space-x-3">
              <Skull className="h-6 w-6 text-orange-600" />
              <h3 className="text-lg font-semibold text-white">Chernobyl Survivors</h3>
            </div>
            <p className="text-gray-400 text-sm">
              Experience the Zone like never before. Organic roleplay, deadly anomalies, 
              and the constant struggle for survival await you.
            </p>
            <div className="flex items-center space-x-2">
              <RadioIcon className="h-4 w-4 text-green-400" />
              <span className="text-green-400 text-sm">Server Online</span>
            </div>
          </div>

          {/* Quick Links */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-white flex items-center">
              <Shield className="h-5 w-5 text-yellow-400 mr-2" />
              Quick Links
            </h3>
            <div className="space-y-2">
              <a href="/rules" className="block text-gray-400 hover:text-orange-400 transition-colors text-sm">
                Server Rules
              </a>
              <a href="/lore" className="block text-gray-400 hover:text-orange-400 transition-colors text-sm">
                Zone Lore
              </a>
              <a href="/community" className="block text-gray-400 hover:text-orange-400 transition-colors text-sm">
                Join Community
              </a>
              <a href="/tips" className="block text-gray-400 hover:text-orange-400 transition-colors text-sm">
                Survival Tips
              </a>
            </div>
          </div>

          {/* Warning */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-orange-400">Zone Warning</h3>
            <div className="bg-zinc-800 p-4 rounded-lg border border-orange-600">
              <p className="text-yellow-400 text-sm font-medium">
                ⚠️ The Zone is dangerous
              </p>
              <p className="text-gray-400 text-xs mt-1">
                Radiation levels high. Anomalies detected. 
                Enter at your own risk, Stalker.
              </p>
            </div>
          </div>
        </div>

        <div className="border-t border-slate-600 mt-8 pt-6">
          <div className="flex flex-col md:flex-row justify-between items-center space-y-4 md:space-y-0">
            <p className="text-gray-500 text-sm">
              © 2025 Chernobyl Survivors DayZ Server. The Zone remembers all.
            </p>
            <p className="text-gray-500 text-xs">
              S.T.A.L.K.E.R. Theme | Organic Roleplay | Age 15+
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;