import React from 'react';
import { Loader2, Zap } from 'lucide-react';

export const LoadingSpinner = ({ size = "default", className = "" }) => {
  const sizeClasses = {
    small: "h-4 w-4",
    default: "h-6 w-6", 
    large: "h-8 w-8"
  };

  return (
    <Loader2 className={`animate-spin text-orange-400 ${sizeClasses[size]} ${className}`} />
  );
};

export const LoadingSkeleton = ({ lines = 3, className = "" }) => {
  return (
    <div className={`space-y-3 ${className}`}>
      {Array.from({ length: lines }).map((_, index) => (
        <div key={index} className="bg-zinc-800 rounded animate-pulse h-4"></div>
      ))}
    </div>
  );
};

export const LoadingCard = ({ className = "" }) => {
  return (
    <div className={`bg-zinc-900 border border-slate-600 rounded-xl p-6 ${className}`}>
      <div className="animate-pulse">
        <div className="bg-zinc-800 rounded h-6 w-3/4 mb-4"></div>
        <div className="space-y-3">
          <div className="bg-zinc-800 rounded h-4"></div>
          <div className="bg-zinc-800 rounded h-4 w-5/6"></div>
          <div className="bg-zinc-800 rounded h-4 w-4/6"></div>
        </div>
      </div>
    </div>
  );
};

export const LoadingPage = ({ message = "Loading Zone data..." }) => {
  return (
    <div className="min-h-screen bg-black flex items-center justify-center">
      <div className="text-center">
        <div className="mb-6 flex justify-center">
          <div className="bg-orange-600/20 p-4 rounded-full border border-orange-600 animate-pulse">
            <Zap className="h-12 w-12 text-orange-400" />
          </div>
        </div>
        
        <h2 className="text-2xl font-bold text-white mb-4">
          Accessing the Zone...
        </h2>
        
        <p className="text-gray-400 mb-6">
          {message}
        </p>
        
        <div className="flex justify-center">
          <LoadingSpinner size="large" />
        </div>
      </div>
    </div>
  );
};

export const ErrorMessage = ({ error, onRetry, className = "" }) => {
  return (
    <div className={`bg-red-900/20 border border-red-600 rounded-lg p-6 ${className}`}>
      <div className="text-center">
        <h3 className="text-lg font-semibold text-red-400 mb-2">
          Zone Access Error
        </h3>
        <p className="text-gray-300 mb-4">
          {error || "An unexpected error occurred while accessing the Zone."}
        </p>
        {onRetry && (
          <button
            onClick={onRetry}
            className="bg-red-600 hover:bg-red-700 text-white font-medium px-4 py-2 rounded-lg transition-colors"
          >
            Retry Connection
          </button>
        )}
      </div>
    </div>
  );
};

export default LoadingSpinner;