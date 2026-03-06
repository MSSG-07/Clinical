'use client';
import React from 'react';
import Link from 'next/link';
import { Users, ChevronRight, AlertCircle } from 'lucide-react';
import type { Patient } from '@/types/clinical';
import { getStatusColor, getStatusBadge, calculateAge, formatDate } from '@/utils/helpers';

interface PatientOverviewPanelProps {
  patients: Patient[];
}

export default function PatientOverviewPanel({ patients }: PatientOverviewPanelProps) {
  if (!patients || patients.length === 0) {
    return (
      <div className="card">
        <div className="card-header">
          <h3 className="card-title flex items-center gap-2">
            <Users className="w-5 h-5 text-indigo-400" />
            Patient Overview
          </h3>
        </div>
        <div className="flex flex-col items-center justify-center py-12 text-center">
          <AlertCircle className="w-12 h-12 text-slate-600 mb-3" />
          <p className="text-slate-400 text-sm">No patients found</p>
          <p className="text-slate-500 text-xs mt-1">
            Use the "Seed Data" button to generate demo patients
          </p>
        </div>
      </div>
    );
  }

  // Sort: critical patients first
  const sortedPatients = [...patients].sort((a, b) => {
    const priority: Record<string, number> = {
      critical: 0,
      under_observation: 1,
      active: 2,
      stable: 3,
      discharged: 4,
    };
    return (priority[a.status] ?? 5) - (priority[b.status] ?? 5);
  });

  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <Users className="w-5 h-5 text-indigo-400" />
          Patient Overview
        </h3>
        <Link
          href="/patients"
          className="text-sm text-indigo-400 hover:text-indigo-300 flex items-center gap-1"
        >
          View All <ChevronRight className="w-4 h-4" />
        </Link>
      </div>

      <div className="space-y-2 max-h-96 overflow-y-auto scrollbar-thin">
        {sortedPatients.map((patient) => {
          const id = patient._id || patient.id || '';
          return (
            <Link
              key={id}
              href={`/patients/${id}`}
              className="flex items-center justify-between p-3 bg-slate-700/30 hover:bg-slate-700/50 rounded-lg transition-colors group"
            >
              <div className="flex items-center gap-3">
                <div
                  className={`w-10 h-10 rounded-full flex items-center justify-center text-sm font-semibold ${
                    patient.status === 'critical'
                      ? 'bg-red-500/20 text-red-400'
                      : 'bg-indigo-500/20 text-indigo-400'
                  }`}
                >
                  {patient.first_name[0]}
                  {patient.last_name[0]}
                </div>
                <div>
                  <p className="text-sm font-medium text-white group-hover:text-indigo-400 transition-colors">
                    {patient.first_name} {patient.last_name}
                  </p>
                  <p className="text-xs text-slate-400">
                    MRN: {patient.mrn} · Age:{' '}
                    {patient.date_of_birth ? calculateAge(patient.date_of_birth) : 'N/A'} ·{' '}
                    {patient.department || 'General'}
                  </p>
                </div>
              </div>
              <div className="flex items-center gap-3">
                {patient.room_number && (
                  <span className="text-xs text-slate-400">Room {patient.room_number}</span>
                )}
                <span className={`badge ${getStatusBadge(patient.status)}`}>
                  {patient.status.replace('_', ' ')}
                </span>
              </div>
            </Link>
          );
        })}
      </div>
    </div>
  );
}
