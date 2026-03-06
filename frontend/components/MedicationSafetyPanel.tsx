'use client';
import React from 'react';
import {
  Pill,
  AlertTriangle,
  ShieldAlert,
  CheckCircle,
  Clock,
  ChevronRight,
} from 'lucide-react';
import type { Medication } from '@/types/clinical';
import { getSeverityColor, getSeverityBg } from '@/utils/helpers';

interface MedicationSafetyPanelProps {
  medications: Medication[];
  allergies?: string[];
}

export default function MedicationSafetyPanel({
  medications,
  allergies = [],
}: MedicationSafetyPanelProps) {
  const activeMeds = medications.filter((m) => m.status === 'active');
  const interactionCount = activeMeds.reduce(
    (acc, m) => acc + (m.interactions?.length || 0),
    0
  );
  const allergyAlertCount = activeMeds.reduce(
    (acc, m) => acc + (m.allergy_alerts?.length || 0),
    0
  );

  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <Pill className="w-5 h-5 text-purple-400" />
          Medication & Allergy Guard
        </h3>
      </div>

      {/* Safety Summary */}
      <div className="grid grid-cols-3 gap-3 mb-4">
        <div className="p-3 bg-slate-700/30 rounded-lg text-center">
          <p className="text-xl font-bold text-white">{activeMeds.length}</p>
          <p className="text-xs text-slate-400">Active Meds</p>
        </div>
        <div
          className={`p-3 rounded-lg text-center ${
            interactionCount > 0 ? 'bg-orange-500/10 border border-orange-500/20' : 'bg-slate-700/30'
          }`}
        >
          <p className={`text-xl font-bold ${interactionCount > 0 ? 'text-orange-400' : 'text-white'}`}>
            {interactionCount}
          </p>
          <p className="text-xs text-slate-400">Interactions</p>
        </div>
        <div
          className={`p-3 rounded-lg text-center ${
            allergyAlertCount > 0 ? 'bg-red-500/10 border border-red-500/20' : 'bg-slate-700/30'
          }`}
        >
          <p className={`text-xl font-bold ${allergyAlertCount > 0 ? 'text-red-400' : 'text-white'}`}>
            {allergyAlertCount}
          </p>
          <p className="text-xs text-slate-400">Allergy Alerts</p>
        </div>
      </div>

      {/* Known Allergies */}
      {allergies.length > 0 && (
        <div className="mb-4">
          <p className="text-xs font-medium text-slate-400 mb-2 uppercase tracking-wider">
            Known Allergies
          </p>
          <div className="flex flex-wrap gap-2">
            {allergies.map((allergy, i) => (
              <span key={i} className="badge badge-critical">
                <AlertTriangle className="w-3 h-3 mr-1" />
                {allergy}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Active Medications */}
      <div className="space-y-2 max-h-64 overflow-y-auto scrollbar-thin">
        {activeMeds.length === 0 ? (
          <p className="text-slate-400 text-sm text-center py-4">No active medications</p>
        ) : (
          activeMeds.map((med, i) => {
            const id = med._id || med.id || `med-${i}`;
            const hasWarning =
              (med.interactions && med.interactions.length > 0) ||
              (med.allergy_alerts && med.allergy_alerts.length > 0);

            return (
              <div
                key={id}
                className={`p-3 rounded-lg border ${
                  hasWarning
                    ? 'bg-orange-500/5 border-orange-500/20'
                    : 'bg-slate-700/30 border-slate-600/30'
                }`}
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    {hasWarning ? (
                      <ShieldAlert className="w-4 h-4 text-orange-400" />
                    ) : (
                      <CheckCircle className="w-4 h-4 text-emerald-400" />
                    )}
                    <div>
                      <p className="text-sm font-medium text-white">{med.name}</p>
                      <p className="text-xs text-slate-400">
                        {med.dosage} · {med.route} · {med.frequency}
                      </p>
                    </div>
                  </div>
                  <span
                    className={`badge ${
                      med.status === 'active' ? 'badge-success' : 'badge-info'
                    }`}
                  >
                    {med.status}
                  </span>
                </div>

                {/* Drug Interactions */}
                {med.interactions && med.interactions.length > 0 && (
                  <div className="mt-2 pl-6 space-y-1">
                    {med.interactions.map((interaction, j) => (
                      <div
                        key={j}
                        className={`text-xs p-2 rounded ${getSeverityBg(interaction.severity)}`}
                      >
                        <span className={`font-medium ${getSeverityColor(interaction.severity)}`}>
                          ⚠ {interaction.description}
                        </span>
                      </div>
                    ))}
                  </div>
                )}

                {/* Warnings */}
                {med.warnings && med.warnings.length > 0 && (
                  <div className="mt-2 pl-6">
                    {med.warnings.map((warning, j) => (
                      <p key={j} className="text-xs text-yellow-400">
                        ⚠ {warning}
                      </p>
                    ))}
                  </div>
                )}
              </div>
            );
          })
        )}
      </div>
    </div>
  );
}
