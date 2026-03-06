'use client';
import React from 'react';
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer } from 'recharts';
import { Target, AlertTriangle } from 'lucide-react';
import type { PatientRiskProfile, RiskRadarData } from '@/types/clinical';

interface RiskRadarChartProps {
  riskProfile: PatientRiskProfile | null;
}

export default function RiskRadarChart({ riskProfile }: RiskRadarChartProps) {
  if (!riskProfile || !riskProfile.risks || riskProfile.risks.length === 0) {
    return (
      <div className="card">
        <div className="card-header">
          <h3 className="card-title flex items-center gap-2">
            <Target className="w-5 h-5 text-cyan-400" />
            Patient Risk Radar
          </h3>
        </div>
        <p className="text-slate-400 text-sm text-center py-8">No risk data available</p>
      </div>
    );
  }

  const riskLevel = riskProfile.risk_level || 'low';
  const overallRisk = riskProfile.overall_risk || 0;

  const riskLevelColors: Record<string, string> = {
    low: 'text-emerald-400',
    moderate: 'text-yellow-400',
    high: 'text-orange-400',
    critical: 'text-red-400',
  };

  const radarData = riskProfile.risks.map((r) => ({
    subject: r.label || r.category,
    value: Math.round(r.value * 100),
    fullMark: 100,
  }));

  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <Target className="w-5 h-5 text-cyan-400" />
          Patient Risk Radar
        </h3>
        <div className="flex items-center gap-2">
          <span className="text-xs text-slate-400">Overall:</span>
          <span
            className={`text-sm font-bold ${riskLevelColors[riskLevel] || 'text-slate-300'}`}
          >
            {Math.round(overallRisk * 100)}%
          </span>
        </div>
      </div>

      {/* Radar Chart */}
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <RadarChart data={radarData} cx="50%" cy="50%" outerRadius="70%">
            <PolarGrid stroke="#334155" />
            <PolarAngleAxis
              dataKey="subject"
              tick={{ fill: '#94A3B8', fontSize: 11 }}
            />
            <PolarRadiusAxis
              angle={30}
              domain={[0, 100]}
              tick={{ fill: '#64748B', fontSize: 10 }}
            />
            <Radar
              name="Risk"
              dataKey="value"
              stroke="#6366F1"
              fill="#6366F1"
              fillOpacity={0.25}
              strokeWidth={2}
            />
          </RadarChart>
        </ResponsiveContainer>
      </div>

      {/* Risk Breakdown */}
      <div className="mt-3 space-y-2">
        {riskProfile.risks.map((risk, i) => {
          const pct = Math.round(risk.value * 100);
          let barColor = 'bg-emerald-500';
          if (pct > 70) barColor = 'bg-red-500';
          else if (pct > 50) barColor = 'bg-orange-500';
          else if (pct > 30) barColor = 'bg-yellow-500';

          return (
            <div key={i}>
              <div className="flex items-center justify-between mb-1">
                <span className="text-xs text-slate-400">{risk.label || risk.category}</span>
                <span className="text-xs font-medium text-slate-300">{pct}%</span>
              </div>
              <div className="h-1.5 bg-slate-700 rounded-full overflow-hidden">
                <div
                  className={`h-full rounded-full transition-all ${barColor}`}
                  style={{ width: `${pct}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>

      {/* Contributing Factors */}
      {riskProfile.contributing_factors && riskProfile.contributing_factors.length > 0 && (
        <div className="mt-4 pt-3 border-t border-slate-700">
          <p className="text-xs font-medium text-slate-400 mb-2 uppercase tracking-wider">
            Contributing Factors
          </p>
          <div className="space-y-1">
            {riskProfile.contributing_factors.map((factor, i) => (
              <div key={i} className="flex items-center gap-2 text-xs text-slate-300">
                <AlertTriangle className="w-3 h-3 text-yellow-400 flex-shrink-0" />
                {factor}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
