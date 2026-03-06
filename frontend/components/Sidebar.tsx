'use client';
import React from 'react';
import Link from 'next/link';
import { useRouter } from 'next/router';
import {
  LayoutDashboard,
  Users,
  Activity,
  Pill,
  FlaskConical,
  Bell,
  Lightbulb,
  GitBranch,
  Clock,
  Shield,
  ChevronLeft,
  ChevronRight,
  Heart,
} from 'lucide-react';
import { useAppContext } from '@/context/AppContext';

const navItems = [
  { href: '/', icon: LayoutDashboard, label: 'Dashboard' },
  { href: '/patients', icon: Users, label: 'Patients' },
  { href: '/vitals', icon: Activity, label: 'Vital Signs' },
  { href: '/medications', icon: Pill, label: 'Medications' },
  { href: '/labs', icon: FlaskConical, label: 'Lab Results' },
  { href: '/alerts', icon: Bell, label: 'Alerts' },
  { href: '/recommendations', icon: Lightbulb, label: 'Recommendations' },
  { href: '/workflow', icon: GitBranch, label: 'Workflow' },
  { href: '/timeline', icon: Clock, label: 'Timeline' },
];

export default function Sidebar() {
  const router = useRouter();
  const { sidebarCollapsed, toggleSidebar } = useAppContext();

  return (
    <aside
      className={`fixed left-0 top-0 h-full bg-slate-800/95 backdrop-blur-sm border-r border-slate-700 z-40 transition-all duration-300 ${
        sidebarCollapsed ? 'w-16' : 'w-64'
      }`}
    >
      {/* Header */}
      <div className="flex items-center justify-between p-4 border-b border-slate-700">
        {!sidebarCollapsed && (
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-indigo-600 rounded-lg flex items-center justify-center">
              <Shield className="w-5 h-5 text-white" />
            </div>
            <div>
              <h1 className="text-sm font-bold text-white">Clinical</h1>
              <p className="text-xs text-indigo-400">Guardian</p>
            </div>
          </div>
        )}
        {sidebarCollapsed && (
          <div className="w-8 h-8 bg-indigo-600 rounded-lg flex items-center justify-center mx-auto">
            <Shield className="w-5 h-5 text-white" />
          </div>
        )}
      </div>

      {/* Navigation */}
      <nav className="mt-4 px-2 space-y-1 overflow-y-auto scrollbar-thin" style={{ maxHeight: 'calc(100vh - 140px)' }}>
        {navItems.map((item) => {
          const isActive = router.pathname === item.href;
          const Icon = item.icon;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={isActive ? 'sidebar-link-active' : 'sidebar-link'}
              title={sidebarCollapsed ? item.label : undefined}
            >
              <Icon className="w-5 h-5 flex-shrink-0" />
              {!sidebarCollapsed && <span className="text-sm">{item.label}</span>}
            </Link>
          );
        })}
      </nav>

      {/* Toggle button */}
      <button
        onClick={toggleSidebar}
        className="absolute bottom-4 right-0 translate-x-1/2 w-6 h-6 bg-slate-700 hover:bg-slate-600 border border-slate-600 rounded-full flex items-center justify-center text-slate-400 hover:text-white transition-colors"
      >
        {sidebarCollapsed ? (
          <ChevronRight className="w-3 h-3" />
        ) : (
          <ChevronLeft className="w-3 h-3" />
        )}
      </button>

      {/* Footer */}
      <div className="absolute bottom-4 left-0 right-0 px-4">
        {!sidebarCollapsed && (
          <div className="flex items-center gap-2 text-xs text-slate-500">
            <Heart className="w-3 h-3 text-red-400" />
            <span>CDSS v1.0</span>
          </div>
        )}
      </div>
    </aside>
  );
}
