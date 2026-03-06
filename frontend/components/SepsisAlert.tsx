'use client';
import React from 'react';
import { ShieldAlert, Thermometer, Heart, Wind, Activity } from 'lucide-react';
import type { VitalSigns } from '@/types/clinical';

interface SepsisAlertProps {
  vitals: VitalSigns | null;
  patientConditions?: string[];
}

export default function SepsisAlert({ vitals, patientConditions = [] }: SepsisAlertProps) {
  if (!vitals) return null;

  // Calculate qSOFA score
  let qSOFA = 0;
  const qSOFACriteria: { label: string; met: boolean; icon: React.FC<any> }[] = [];

  // Respiratory rate >= 22
  if (vitals.respiratory_rate && vitals.respiratory_rate >= 22) {
    qSOFA++;
    qSOFACriteria.push({ label: 'Respiratory Rate ≥ 22/min', met: true, icon: Wind });
  } else {
    qSOFACriteria.push({ label: 'Respiratory Rate ≥ 22/min', met: false, icon: Wind });
  }

  // Systolic BP <= 100
  if (vitals.systolic_bp && vitals.systolic_bp <= 100) {
    qSOFA++;
    qSOFACriteria.push({ label: 'Systolic BP ≤ 100 mmHg', met: true, icon: Activity });
  } else {
    qSOFACriteria.push({ label: 'Systolic BP ≤ 100 mmHg', met: false, icon: Activity });
  }

  // Altered mental status (GCS < 15)
  if (vitals.gcs_score && vitals.gcs_score < 15) {
    qSOFA++;
    qSOFACriteria.push({ label: 'Altered Mental Status (GCS < 15)', met: true, icon: Activity });
  } else {
    qSOFACriteria.push({ label: 'Altered Mental Status (GCS < 15)', met: false, icon: Activity });
  }

  // Calculate SIRS criteria
  let sirsCount = 0;
  const sirsCriteria: { label: string; met: boolean }[] = [];

  if (vitals.temperature && (vitals.temperature > 38.3 || vitals.temperature < 36.0)) {
    sirsCount++;
    sirsCriteria.push({ label: `Temp: ${vitals.temperature}°C (>38.3 or <36.0)`, met: true });
  } else {
    sirsCriteria.push({ label: 'Temperature abnormal', met: false });
  }

  if (vitals.heart_rate && vitals.heart_rate > 90) {
    sirsCount++;
    sirsCriteria.push({ label: `HR: ${vitals.heart_rate} bpm (>90)`, met: true });
  } else {
    sirsCriteria.push({ label: 'Heart rate > 90', met: false });
  }

  if (vitals.respiratory_rate && vitals.respiratory_rate > 20) {
    sirsCount++;
    sirsCriteria.push({ label: `RR: ${vitals.respiratory_rate}/min (>20)`, met: true });
  } else {
    sirsCriteria.push({ label: 'Respiratory rate > 20', met: false });
  }

  const sepsisRisk = qSOFA >= 2 ? 'high' : sirsCount >= 2 ? 'moderate' : 'low';

  if (sepsisRisk === 'low') return null;

  return (
    <div
      className={`card border ${
        sepsisRisk === 'high'
          ? 'border-red-500/30 bg-red-500/5'
          : 'border-yellow-500/30 bg-yellow-500/5'
      }`}
    >
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <ShieldAlert
            className={`w-5 h-5 ${
              sepsisRisk === 'high' ? 'text-red-400 animate-pulse' : 'text-yellow-400'
            }`}
          />
          Sepsis Risk Detection
        </h3>
        <span
          className={`badge ${
            sepsisRisk === 'high' ? 'badge-critical' : 'badge-medium'
          }`}
        >
          {sepsisRisk.toUpperCase()} RISK
        </span>
      </div>

      {/* qSOFA Score */}
      <div className="mb-4">
        <div className="flex items-center justify-between mb-2">
          <span className="text-sm font-medium text-slate-300">qSOFA Score</span>
          <span
            className={`text-lg font-bold ${
              qSOFA >= 2 ? 'text-red-400' : 'text-yellow-400'
            }`}
          >
            {qSOFA}/3
          </span>
        </div>
        <div className="space-y-1">
          {qSOFACriteria.map((c, i) => {
            const Icon = c.icon;
            return (
              <div key={i} className="flex items-center gap-2 text-xs">
                <Icon className={`w-3 h-3 ${c.met ? 'text-red-400' : 'text-slate-500'}`} />
                <span className={c.met ? 'text-red-300' : 'text-slate-500'}>
                  {c.label}
                </span>
                <span className="ml-auto">
                  {c.met ? '✓' : '✗'}
                </span>
              </div>
            );
          })}
        </div>
      </div>

      {/* SIRS Criteria */}
      <div>
        <div className="flex items-center justify-between mb-2">
          <span className="text-sm font-medium text-slate-300">SIRS Criteria</span>
          <span
            className={`text-lg font-bold ${
              sirsCount >= 2 ? 'text-yellow-400' : 'text-slate-400'
            }`}
          >
            {sirsCount}/4
          </span>
        </div>
        <div className="space-y-1">
          {sirsCriteria.map((c, i) => (
            <div key={i} className="flex items-center gap-2 text-xs">
              <span
                className={`w-2 h-2 rounded-full ${
                  c.met ? 'bg-yellow-400' : 'bg-slate-600'
                }`}
              />
              <span className={c.met ? 'text-yellow-300' : 'text-slate-500'}>
                {c.label}
              </span>
            </div>
          ))}
        </div>
      </div>

      {/* Recommendation */}
      {sepsisRisk === 'high' && (
        <div className="mt-4 p-3 bg-red-500/10 rounded-lg border border-red-500/20">
          <p className="text-xs text-red-300 font-medium">
            ⚠ IMMEDIATE ATTENTION REQUIRED: qSOFA ≥ 2 indicates high sepsis risk.
            Consider blood cultures, serum lactate, and broad-spectrum antibiotics per
            Sepsis-3 guidelines.
          </p>
        </div>
      )}
    </div>
  );
}
