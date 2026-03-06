'use client';
import React, { useState } from 'react';
import { Bell, Search, RefreshCw, Database } from 'lucide-react';
import { useAppContext } from '@/context/AppContext';
import { seedAPI } from '@/utils/api';

export default function TopBar() {
  const { triggerRefresh } = useAppContext();
  const [seeding, setSeeding] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');

  const handleSeed = async () => {
    setSeeding(true);
    try {
      await seedAPI.seedData(5);
      triggerRefresh();
      alert('Demo data seeded successfully!');
    } catch (err) {
      alert('Failed to seed data. Make sure the backend is running.');
    } finally {
      setSeeding(false);
    }
  };

  return (
    <header className="sticky top-0 z-30 bg-slate-800/80 backdrop-blur-md border-b border-slate-700 px-6 py-3">
      <div className="flex items-center justify-between">
        {/* Search */}
        <div className="relative flex-1 max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search patients, alerts..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-10 pr-4 py-2 bg-slate-700/50 border border-slate-600 rounded-lg text-sm text-slate-200 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
          />
        </div>

        {/* Actions */}
        <div className="flex items-center gap-3 ml-4">
          <button
            onClick={handleSeed}
            disabled={seeding}
            className="flex items-center gap-2 px-3 py-2 bg-emerald-600/20 hover:bg-emerald-600/30 text-emerald-400 rounded-lg text-sm transition-colors border border-emerald-600/30"
            title="Seed demo data"
          >
            <Database className="w-4 h-4" />
            {seeding ? 'Seeding...' : 'Seed Data'}
          </button>

          <button
            onClick={triggerRefresh}
            className="p-2 text-slate-400 hover:text-white hover:bg-slate-700 rounded-lg transition-colors"
            title="Refresh data"
          >
            <RefreshCw className="w-4 h-4" />
          </button>

          <button className="relative p-2 text-slate-400 hover:text-white hover:bg-slate-700 rounded-lg transition-colors">
            <Bell className="w-4 h-4" />
            <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full" />
          </button>

          <div className="flex items-center gap-2 pl-3 border-l border-slate-700">
            <div className="w-8 h-8 bg-indigo-600 rounded-full flex items-center justify-center text-white text-sm font-medium">
              DR
            </div>
            <span className="text-sm text-slate-300 hidden sm:block">Dr. Admin</span>
          </div>
        </div>
      </div>
    </header>
  );
}
