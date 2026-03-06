'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { FlaskConical, Activity } from 'lucide-react';
import { patientAPI, labsAPI } from '@/utils/api';
import { useAppContext } from '@/context/AppContext';
import { dummyPatients, dummyLabs } from '@/utils/dummyData';
import type { Patient, LabResult } from '@/types/clinical';

export default function LabsPage() {
  const { refreshKey } = useAppContext();
  const [patients, setPatients] = useState<Patient[]>([]);
  const [selectedPatient, setSelectedPatient] = useState<string>('');
  const [labs, setLabs] = useState<LabResult[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPatients();
  }, [refreshKey]);

  useEffect(() => {
    if (selectedPatient) fetchLabs(selectedPatient);
  }, [selectedPatient]);

  const fetchPatients = async () => {
    try {
      const res = await patientAPI.getAll(0, 100);
      const list = res.data?.patients || res.data || [];
      const pList = list.length > 0 ? list : dummyPatients;
      setPatients(pList);
      if (pList.length > 0) setSelectedPatient(pList[0].mrn || pList[0]._id || pList[0].id || '');
    } catch {
      setPatients(dummyPatients);
      if (dummyPatients.length > 0) setSelectedPatient(dummyPatients[0].mrn || '');
    } finally {
      setLoading(false);
    }
  };

  const fetchLabs = async (patientId: string) => {
    try {
      const res = await labsAPI.getByPatient(patientId);
      const list = res.data || [];
      setLabs(list.length > 0 ? list : (dummyLabs[patientId] || []));
    } catch {
      setLabs(dummyLabs[patientId] || []);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <Activity className="w-8 h-8 text-indigo-400 animate-pulse" />
      </div>
    );
  }

  return (
    <>
      <Head>
        <title>Lab Results - Clinical Guardian</title>
      </Head>

      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold text-white flex items-center gap-2">
            <FlaskConical className="w-6 h-6 text-blue-400" />
            Lab Results
          </h1>
        </div>

        <div>
          <select
            value={selectedPatient}
            onChange={(e) => setSelectedPatient(e.target.value)}
            className="w-full max-w-md px-4 py-2.5 bg-slate-800 border border-slate-700 rounded-lg text-sm text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          >
            <option value="">Select patient...</option>
            {patients.map((p) => {
              const pid = p.mrn || p._id || p.id || '';
              return (
                <option key={pid} value={pid}>
                  {p.first_name} {p.last_name} - {p.mrn}
                </option>
              );
            })}
          </select>
        </div>

        {selectedPatient && labs.length > 0 ? (
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Lab Results</h3>
              <span className="text-xs text-slate-400">{labs.length} results</span>
            </div>
            <div className="space-y-2">
              {labs.map((lab, i) => {
                const labId = lab._id || lab.id || `lab-${i}`;
                return (
                  <div
                    key={labId}
                    className={`p-3 rounded-lg border flex items-center justify-between ${
                      lab.is_abnormal
                        ? 'bg-red-500/5 border-red-500/20'
                        : 'bg-slate-700/30 border-slate-600/30'
                    }`}
                  >
                    <div>
                      <p className="text-sm font-medium text-white">{lab.test_name}</p>
                      <p className="text-xs text-slate-400">{lab.category}</p>
                    </div>
                    <div className="text-right">
                      <p
                        className={`text-lg font-bold ${
                          lab.is_abnormal ? 'text-red-400' : 'text-emerald-400'
                        }`}
                      >
                        {lab.value} {lab.unit}
                      </p>
                      {lab.reference_min !== undefined && lab.reference_max !== undefined && (
                        <p className="text-xs text-slate-500">
                          Ref: {lab.reference_min} - {lab.reference_max}
                        </p>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        ) : selectedPatient ? (
          <div className="card text-center py-12">
            <p className="text-slate-400">No lab results for this patient</p>
          </div>
        ) : (
          <div className="card text-center py-12">
            <p className="text-slate-400">Select a patient to view lab results</p>
          </div>
        )}
      </div>
    </>
  );
}
