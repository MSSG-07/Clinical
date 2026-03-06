'use client';
import React from 'react';
import {
  Lightbulb,
  CheckCircle,
  ChevronRight,
  BookOpen,
  Stethoscope,
  TestTube,
  Pill,
} from 'lucide-react';
import type { ClinicalRecommendation } from '@/types/clinical';
import { getSeverityColor, getSeverityBg, formatTimeAgo } from '@/utils/helpers';

interface RecommendationPanelProps {
  recommendations: ClinicalRecommendation[];
}

const typeIcons: Record<string, React.FC<any>> = {
  diagnostic: TestTube,
  treatment: Stethoscope,
  medication: Pill,
  monitoring: BookOpen,
};

export default function RecommendationPanel({ recommendations }: RecommendationPanelProps) {
  const pending = recommendations.filter((r) => !r.accepted);

  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <Lightbulb className="w-5 h-5 text-amber-400" />
          Clinical Recommendations
          {pending.length > 0 && (
            <span className="badge badge-medium">{pending.length}</span>
          )}
        </h3>
      </div>

      <div className="space-y-3 max-h-96 overflow-y-auto scrollbar-thin">
        {recommendations.length === 0 ? (
          <div className="text-center py-8">
            <CheckCircle className="w-10 h-10 text-emerald-500/50 mx-auto mb-2" />
            <p className="text-slate-400 text-sm">No pending recommendations</p>
          </div>
        ) : (
          recommendations.map((rec, i) => {
            const id = rec._id || rec.id || `rec-${i}`;
            const Icon = typeIcons[rec.type] || Lightbulb;

            return (
              <div
                key={id}
                className={`p-3 rounded-lg border ${
                  rec.accepted
                    ? 'bg-slate-700/20 border-slate-700/30 opacity-60'
                    : getSeverityBg(rec.priority)
                }`}
              >
                <div className="flex items-start gap-3">
                  <div
                    className={`p-1.5 rounded-lg ${
                      rec.accepted ? 'bg-emerald-500/10' : 'bg-slate-700/50'
                    }`}
                  >
                    <Icon
                      className={`w-4 h-4 ${
                        rec.accepted ? 'text-emerald-400' : getSeverityColor(rec.priority)
                      }`}
                    />
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between gap-2">
                      <p className="text-sm font-medium text-white truncate">{rec.title}</p>
                      <span
                        className={`badge text-xs ${
                          rec.priority === 'urgent'
                            ? 'badge-critical'
                            : rec.priority === 'high'
                            ? 'badge-high'
                            : rec.priority === 'medium'
                            ? 'badge-medium'
                            : 'badge-low'
                        }`}
                      >
                        {rec.priority}
                      </span>
                    </div>
                    <p className="text-xs text-slate-400 mt-1">{rec.description}</p>
                    {rec.rationale && (
                      <p className="text-xs text-slate-500 mt-1 italic">
                        Rationale: {rec.rationale}
                      </p>
                    )}
                    {rec.evidence_level && (
                      <span className="inline-flex items-center gap-1 mt-1 text-xs text-indigo-400">
                        <BookOpen className="w-3 h-3" />
                        Evidence: {rec.evidence_level}
                      </span>
                    )}
                    {rec.actions && rec.actions.length > 0 && (
                      <div className="mt-2 space-y-1">
                        {rec.actions.map((action, j) => (
                          <div key={j} className="flex items-center gap-1.5 text-xs text-slate-300">
                            <ChevronRight className="w-3 h-3 text-slate-500" />
                            {action}
                          </div>
                        ))}
                      </div>
                    )}
                    {rec.accepted && (
                      <div className="flex items-center gap-1 mt-2 text-xs text-emerald-400">
                        <CheckCircle className="w-3 h-3" />
                        Accepted{rec.accepted_by ? ` by ${rec.accepted_by}` : ''}
                      </div>
                    )}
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
