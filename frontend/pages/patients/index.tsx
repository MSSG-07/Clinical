'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import Link from 'next/link';
import {
  Users,
  Search,
  Plus,
  ChevronRight,
  Activity,
  AlertCircle,
} from 'lucide-react';
import { patientAPI } from '@/utils/api';
import { useAppContext } from '@/context/AppContext';
import {
  getStatusBadge,
  calculateAge,
  formatDate,
} from '@/utils/helpers';
import { dummyPatients } from '@/utils/dummyData';
import type { Patient } from '@/types/clinical';

export default function PatientsPage() {
  const { refreshKey } = useAppContext();
  const [patients, setPatients] = useState<Patient[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    fetchPatients();
  }, [refreshKey]);

  const fetchPatients = async () => {
    setLoading(true);
    try {
      const res = await patientAPI.getAll(0, 100);
      const list = res.data?.patients || res.data || [];
      setPatients(list.length > 0 ? list : dummyPatients);
    } catch (err) {
      console.error('Failed to fetch patients:', err);
      setPatients(dummyPatients);
    } finally {
      setLoading(false);
    }
  };

  const filtered = patients.filter((p) => {
    const q = searchQuery.toLowerCase();
    return (
      p.first_name?.toLowerCase().includes(q) ||
      p.last_name?.toLowerCase().includes(q) ||
      p.mrn?.toLowerCase().includes(q) ||
      p.department?.toLowerCase().includes(q)
    );
  });

  // Sort: critical first
  const sortedPatients = [...filtered].sort((a, b) => {
    const priority: Record<string, number> = {
      critical: 0,
      under_observation: 1,
      active: 2,
      stable: 3,
      discharged: 4,
    };
    return (priority[a.status] ?? 5) - (priority[b.status] ?? 5);
  });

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
        <title>Patients - Clinical Guardian</title>
      </Head>

      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-white">Patients</h1>
            <p className="text-slate-400 text-sm mt-1">
              {patients.length} total patients
            </p>
          </div>
        </div>

        {/* Search */}
        <div className="relative max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search by name, MRN, or department..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-10 pr-4 py-2.5 bg-slate-800 border border-slate-700 rounded-lg text-sm text-slate-200 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        {/* Patient List */}
        {sortedPatients.length === 0 ? (
          <div className="card text-center py-12">
            <AlertCircle className="w-12 h-12 text-slate-600 mx-auto mb-3" />
            <p className="text-slate-400">
              {searchQuery ? 'No patients match your search' : 'No patients found. Use "Seed Data" to generate demo data.'}
            </p>
          </div>
        ) : (
          <div className="grid gap-3">
            {/* Table header */}
            <div className="grid grid-cols-12 gap-4 px-4 py-2 text-xs font-medium text-slate-500 uppercase tracking-wider">
              <div className="col-span-3">Patient</div>
              <div className="col-span-2">MRN</div>
              <div className="col-span-1">Age</div>
              <div className="col-span-2">Department</div>
              <div className="col-span-1">Room</div>
              <div className="col-span-2">Status</div>
              <div className="col-span-1"></div>
            </div>

            {sortedPatients.map((patient) => {
              const id = patient.mrn || patient._id || patient.id || '';
              return (
                <Link
                  key={id}
                  href={`/patients/${id}`}
                  className="grid grid-cols-12 gap-4 items-center px-4 py-3 bg-slate-800 border border-slate-700 rounded-lg hover:bg-slate-700/50 hover:border-slate-600 transition-all group"
                >
                  <div className="col-span-3 flex items-center gap-3">
                    <div
                      className={`w-9 h-9 rounded-full flex items-center justify-center text-sm font-semibold ${
                        patient.status === 'critical'
                          ? 'bg-red-500/20 text-red-400'
                          : 'bg-indigo-500/20 text-indigo-400'
                      }`}
                    >
                      {patient.first_name?.[0]}
                      {patient.last_name?.[0]}
                    </div>
                    <div>
                      <p className="text-sm font-medium text-white group-hover:text-indigo-400 transition-colors">
                        {patient.first_name} {patient.last_name}
                      </p>
                      <p className="text-xs text-slate-500">{patient.gender}</p>
                    </div>
                  </div>
                  <div className="col-span-2 text-sm text-slate-400">{patient.mrn}</div>
                  <div className="col-span-1 text-sm text-slate-400">
                    {patient.date_of_birth ? calculateAge(patient.date_of_birth) : '-'}
                  </div>
                  <div className="col-span-2 text-sm text-slate-400">
                    {patient.department || '-'}
                  </div>
                  <div className="col-span-1 text-sm text-slate-400">
                    {patient.room_number || '-'}
                  </div>
                  <div className="col-span-2">
                    <span className={`badge ${getStatusBadge(patient.status)}`}>
                      {patient.status.replace('_', ' ')}
                    </span>
                  </div>
                  <div className="col-span-1 flex justify-end">
                    <ChevronRight className="w-4 h-4 text-slate-500 group-hover:text-indigo-400 transition-colors" />
                  </div>
                </Link>
              );
            })}
          </div>
        )}
      </div>
    </>
  );
}
