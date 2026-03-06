'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { Clock, Activity } from 'lucide-react';
import { patientAPI, workflowAPI } from '@/utils/api';
import { useAppContext } from '@/context/AppContext';
import ClinicalTimeline from '@/components/ClinicalTimeline';
import { dummyPatients, dummyTimeline } from '@/utils/dummyData';
import type { Patient, ClinicalTimelineEvent } from '@/types/clinical';

export default function TimelinePage() {
  const { refreshKey } = useAppContext();
  const [patients, setPatients] = useState<Patient[]>([]);
  const [selectedPatient, setSelectedPatient] = useState<string>('');
  const [timeline, setTimeline] = useState<ClinicalTimelineEvent[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPatients();
  }, [refreshKey]);

  useEffect(() => {
    if (selectedPatient) fetchTimeline(selectedPatient);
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

  const fetchTimeline = async (patientId: string) => {
    try {
      const res = await workflowAPI.getTimeline(patientId);
      const list = res.data || [];
      setTimeline(list.length > 0 ? list : (dummyTimeline[patientId] || []));
    } catch {
      setTimeline(dummyTimeline[patientId] || []);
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
        <title>Timeline - Clinical Guardian</title>
      </Head>

      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold text-white flex items-center gap-2">
            <Clock className="w-6 h-6 text-sky-400" />
            Clinical Decision Timeline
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

        {selectedPatient ? (
          <ClinicalTimeline events={timeline} />
        ) : (
          <div className="card text-center py-12">
            <p className="text-slate-400">Select a patient to view clinical timeline</p>
          </div>
        )}
      </div>
    </>
  );
}
