'use client';
import React from 'react';
import {
  GitBranch,
  CheckCircle,
  Clock,
  AlertCircle,
  ArrowRight,
  User,
} from 'lucide-react';
import type { WorkflowEvent } from '@/types/clinical';
import { formatTimeAgo, getSeverityBg, getSeverityColor } from '@/utils/helpers';

interface WorkflowMonitorProps {
  events: WorkflowEvent[];
}

const statusIcons: Record<string, React.FC<any>> = {
  completed: CheckCircle,
  in_progress: Clock,
  pending: AlertCircle,
  scheduled: Clock,
};

const statusColors: Record<string, string> = {
  completed: 'text-emerald-400',
  in_progress: 'text-blue-400',
  pending: 'text-yellow-400',
  scheduled: 'text-slate-400',
  cancelled: 'text-red-400',
};

export default function WorkflowMonitor({ events }: WorkflowMonitorProps) {
  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <GitBranch className="w-5 h-5 text-teal-400" />
          Hospital Workflow
        </h3>
      </div>

      <div className="space-y-3 max-h-96 overflow-y-auto scrollbar-thin">
        {events.length === 0 ? (
          <p className="text-slate-400 text-sm text-center py-8">No workflow events</p>
        ) : (
          events.map((event, i) => {
            const id = event._id || event.id || `wf-${i}`;
            const StatusIcon = statusIcons[event.status] || AlertCircle;

            return (
              <div
                key={id}
                className="flex items-start gap-3 p-3 bg-slate-700/30 rounded-lg hover:bg-slate-700/50 transition-colors"
              >
                <div className="flex flex-col items-center">
                  <StatusIcon
                    className={`w-5 h-5 ${statusColors[event.status] || 'text-slate-400'}`}
                  />
                  {i < events.length - 1 && (
                    <div className="w-0.5 h-6 bg-slate-600 mt-1" />
                  )}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center justify-between gap-2">
                    <p className="text-sm font-medium text-white truncate">
                      {event.title}
                    </p>
                    <span
                      className={`badge text-xs ${
                        event.priority === 'urgent'
                          ? 'badge-critical'
                          : event.priority === 'high'
                          ? 'badge-high'
                          : 'badge-info'
                      }`}
                    >
                      {event.priority}
                    </span>
                  </div>
                  <p className="text-xs text-slate-400 mt-0.5">{event.description}</p>
                  <div className="flex items-center gap-3 mt-2 text-xs text-slate-500">
                    <span className="flex items-center gap-1">
                      <ArrowRight className="w-3 h-3" />
                      {event.department}
                    </span>
                    {event.assigned_to && (
                      <span className="flex items-center gap-1">
                        <User className="w-3 h-3" />
                        {event.assigned_to}
                      </span>
                    )}
                    <span
                      className={`capitalize ${statusColors[event.status] || 'text-slate-400'}`}
                    >
                      {event.status.replace('_', ' ')}
                    </span>
                  </div>
                </div>
              </div>
            );
          })
        )}
      </div>
    </div>
  );
}
