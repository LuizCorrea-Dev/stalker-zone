import React from 'react';
import { Users, MessageCircle, ExternalLink, Clock, User, MessageSquare } from 'lucide-react';
import { communityService } from '../services/api';
import { useApi } from '../hooks/useApi';
import { LoadingPage, ErrorMessage, LoadingSkeleton } from '../components/Loading';

const Community = () => {
  const { data: communityStats, loading: statsLoading, error: statsError } = useApi(() => communityService.getStats());
  const { data: forumPosts, loading: postsLoading, error: postsError } = useApi(() => communityService.getPosts());

  if (statsLoading && postsLoading) {
    return <LoadingPage message="Loading community data..." />;
  }
  return (
    <div className="min-h-screen bg-black">
      {/* Hero Banner */}
      <section 
        className="relative h-96 bg-cover bg-center bg-no-repeat flex items-center justify-center"
        style={{
          backgroundImage: `linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)), url('https://images.pexels.com/photos/4888482/pexels-photo-4888482.jpeg')`
        }}
      >
        <div className="text-center max-w-4xl mx-auto px-4">
          <div className="mb-6 flex justify-center">
            <div className="bg-blue-600/20 p-4 rounded-full border border-blue-600">
              <Users className="h-12 w-12 text-blue-400" />
            </div>
          </div>
          
          <h1 className="text-4xl md:text-6xl font-bold mb-4 text-white tracking-wide">
            STALKER <span className="text-blue-400">COMMUNITY</span>
          </h1>
          
          <p className="text-xl text-gray-300 leading-relaxed">
            Join fellow <span className="text-orange-400">survivors</span> in the fight against the Zone
          </p>
        </div>
      </section>

      {/* Community Content */}
      <section className="py-16 bg-black">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          
          {/* Discord Section */}
          <div className="mb-16">
            <div className="bg-gradient-to-br from-blue-900/30 to-indigo-900/30 border-2 border-blue-600 rounded-xl p-8">
              <div className="text-center">
                <div className="mb-6 flex justify-center">
                  <div className="bg-blue-600 p-4 rounded-full">
                    <MessageCircle className="h-8 w-8 text-white" />
                  </div>
                </div>
                
                <h2 className="text-3xl font-bold text-white mb-4">
                  Join Our Discord Community
                </h2>
                
                <p className="text-gray-300 text-lg mb-8 max-w-3xl mx-auto leading-relaxed">
                  Connect with fellow stalkers, share survival tips, coordinate expeditions, and stay updated 
                  on server events. Our Discord is the central hub for all Zone activities.
                </p>
                
                {/* Stats */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
                  <div className="bg-zinc-800 rounded-lg p-6 border border-slate-600">
                    {statsLoading ? (
                      <LoadingSkeleton lines={2} />
                    ) : (
                      <>
                        <div className="text-3xl font-bold text-blue-400 mb-2">
                          {communityStats?.member_count || "0"}
                        </div>
                        <div className="text-gray-300">Total Members</div>
                      </>
                    )}
                  </div>
                  <div className="bg-zinc-800 rounded-lg p-6 border border-slate-600">
                    {statsLoading ? (
                      <LoadingSkeleton lines={2} />
                    ) : (
                      <>
                        <div className="text-3xl font-bold text-green-400 mb-2">
                          {communityStats?.online_count || "0"}
                        </div>
                        <div className="text-gray-300">Online Now</div>
                      </>
                    )}
                  </div>
                </div>
                
                {/* Discord Button */}
                <a 
                  href={communityStats?.discord_link || "#"}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center bg-blue-600 hover:bg-blue-700 text-white font-bold px-8 py-4 rounded-lg transition-all duration-300 transform hover:scale-105"
                >
                  <MessageCircle className="mr-3 h-6 w-6" />
                  Join Discord Server
                  <ExternalLink className="ml-3 h-5 w-5" />
                </a>
                
                {statsError && (
                  <div className="mt-4">
                    <ErrorMessage error={statsError} />
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Community Forum */}
          <div className="mb-16">
            <div className="text-center mb-12">
              <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
                Community <span className="text-orange-400">Forum</span>
              </h2>
              <p className="text-lg text-gray-400">
                Recent discussions from the Zone
              </p>
            </div>

            <div className="bg-zinc-900 rounded-xl border border-slate-600 overflow-hidden">
              {/* Forum Header */}
              <div className="bg-gradient-to-r from-slate-800 to-zinc-800 p-6 border-b border-slate-600">
                <h3 className="text-xl font-bold text-white flex items-center">
                  <MessageSquare className="mr-3 h-6 w-6 text-orange-400" />
                  Latest Discussions
                </h3>
              </div>
              
              {/* Forum Posts */}
              <div className="divide-y divide-slate-600">
                {postsLoading ? (
                  Array.from({ length: 3 }).map((_, index) => (
                    <div key={index} className="p-6">
                      <LoadingSkeleton lines={3} />
                    </div>
                  ))
                ) : postsError ? (
                  <div className="p-6">
                    <ErrorMessage error={postsError} />
                  </div>
                ) : forumPosts && forumPosts.length > 0 ? (
                  forumPosts.map((post) => (
                  <div key={post.id} className="p-6 hover:bg-zinc-800/50 transition-colors">
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <h4 className="text-lg font-semibold text-white hover:text-orange-400 cursor-pointer transition-colors">
                          {post.title}
                        </h4>
                        <div className="flex items-center space-x-4 mt-2 text-sm text-gray-400">
                          <div className="flex items-center space-x-1">
                            <User className="h-4 w-4" />
                            <span>{post.author}</span>
                          </div>
                          <div className="flex items-center space-x-1">
                            <MessageCircle className="h-4 w-4" />
                            <span>{post.replies} replies</span>
                          </div>
                          <div className="flex items-center space-x-1">
                            <Clock className="h-4 w-4" />
                            <span>{new Date(post.last_activity).toLocaleString()}</span>
                          </div>
                        </div>
                      </div>
                      <div className="ml-4 bg-orange-600/20 px-3 py-1 rounded-full border border-orange-600">
                        <span className="text-orange-400 text-sm font-medium">{post.replies}</span>
                      </div>
                    </div>
                  </div>
                  ))
                ) : (
                  <div className="p-6 text-center text-gray-400">
                    No forum posts available
                  </div>
                )}
              </div>
              
              {/* Forum Footer */}
              <div className="bg-slate-800 p-6 text-center">
                <button className="bg-orange-600 hover:bg-orange-700 text-black font-bold px-6 py-3 rounded-lg transition-colors">
                  View All Discussions
                </button>
              </div>
            </div>
          </div>

          {/* Community Guidelines */}
          <div className="bg-gradient-to-r from-yellow-900/20 to-orange-900/20 border-2 border-yellow-600 rounded-xl p-8">
            <h3 className="text-2xl font-bold text-yellow-400 mb-6 text-center">
              Community Guidelines
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-gray-300">
              <div>
                <h4 className="font-semibold text-white mb-2">Respect Fellow Stalkers</h4>
                <p className="text-sm">Treat all community members with respect, regardless of their experience level in the Zone.</p>
              </div>
              <div>
                <h4 className="font-semibold text-white mb-2">Stay In Character</h4>
                <p className="text-sm">When discussing in-game events, maintain the S.T.A.L.K.E.R. atmosphere and terminology.</p>
              </div>
              <div>
                <h4 className="font-semibold text-white mb-2">No Spoilers</h4>
                <p className="text-sm">Avoid sharing sensitive location information or faction secrets publicly.</p>
              </div>
              <div>
                <h4 className="font-semibold text-white mb-2">Help Newcomers</h4>
                <p className="text-sm">The Zone is harsh enough - help new stalkers learn the ropes and survive their first days.</p>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Community;