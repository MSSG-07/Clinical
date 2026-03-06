'use client';
import React from 'react';
import {
  Clock,
  Activity,
  Pill,
  TestTube,
  Stethoscope,
  FileText,
  AlertTriangle,
  ArrowRight,
  User,
} from 'lucide-react';
import type { ClinicalTimelineEvent } from '@/types/clinical';
import { formatDateTime, formatTimeAgo } from '@/utils/helpers';

interface ClinicalTimelineProps {
  events: ClinicalTimelineEvent[];
}

const eventTypeConfig: Record<string, { icon: React.FC<any>; color: string; bgColor: string }> = {
  vitals: { icon: Activity, color: 'text-emerald-400', bgColor: 'bg-emerald-500/10' },
  medication: { icon: Pill, color: 'text-purple-400', bgColor: 'bg-purple-500/10' },
  lab_result: { icon: TestTube, color: 'text-blue-400', bgColor: 'bg-blue-500/10' },
  diagnosis: { icon: Stethoscope, color: 'text-indigo-400', bgColor: 'bg-indigo-500/10' },
  procedure: { icon: FileText, color: 'text-cyan-400', bgColor: 'bg-cyan-500/10' },
  alert: { icon: AlertTriangle, color: 'text-yellow-400', bgColor: 'bg-yellow-500/10' },
  admission: { icon: ArrowRight, color: 'text-teal-400', bgColor: 'bg-teal-500/10' },
  discharge: { icon: ArrowRight, color: 'text-gray-400', bgColor: 'bg-gray-500/10' },
  note: { icon: FileText, color: 'text-slate-400', bgColor: 'bg-slate-500/10' },
};

export default function ClinicalTimeline({ events }: ClinicalTimelineProps) {
  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <Clock className="w-5 h-5 text-sky-400" />
          Clinical Decision Timeline
        </h3>
      </div>

      <div className="relative max-h-[500px] overflow-y-auto scrollbar-thin">
        {events.length === 0 ? (
          <p className="text-slate-400 text-sm text-center py-8">No timeline events</p>
        ) : (
          <div className="relative">
            {/* Vertical line */}
            <div className="absolute left-5 top-0 bottom-0 w-0.5 bg-slate-700" />

            <div className="space-y-4">
              {events.map((event, i) => {
                const id = event._id || event.id || `tl-${i}`;
                const config = eventTypeConfig[event.event_type] || eventTypeConfig.note;
                const Icon = config.icon;

                return (
                  <div key={id} className="relative flex items-start gap-4 pl-2">
                    {/* Timeline dot */}
                    <div
                      className={`relative z-10 w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${config.bgColor} border border-slate-600`}
                    >
                      <Icon className={`w-4 h-4 ${config.color}`} />
                    </div>

                    {/* Content */}
                    <div className="flex-1 pb-4">
                      <div className="p-3 bg-slate-700/30 rounded-lg hover:bg-slate-700/50 transition-colors">
                        <div className="flex items-center justify-between gap-2">
                          <p className="text-sm font-medium text-white">{event.title}</p>
                          <span className="text-xs text-slate-500 whitespace-nowrap">
                            {event.timestamp ? formatTimeAgo(event.timestamp) : ''}
                          </span>
                        </div>
                        <p className="text-xs text-slate-400 mt-1">{event.description}</p>
                        <div className="flex items-center gap-3 mt-2 text-xs text-slate-500">
                          {event.provider && (
                            <span className="flex items-center gap-1">
                              <User className="w-3 h-3" />
                              {event.provider}
                            </span>
                          )}
                          {event.department && (
                            <span>{event.department}</span>
                          )}
                          <span className={`capitalize ${config.color}`}>
                            {event.event_type.replace('_', ' ')}
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
