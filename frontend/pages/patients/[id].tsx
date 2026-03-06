'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { useRouter } from 'next/router';
import {
  ArrowLeft,
  Activity,
  User,
  Calendar,
  MapPin,
  Phone,
  Heart,
} from 'lucide-react';
import Link from 'next/link';
import { dashboardAPI, vitalsAPI, medicationAPI, alertsAPI, labsAPI, workflowAPI } from '@/utils/api';
import VitalsDisplay from '@/components/VitalsDisplay';
import MedicationSafetyPanel from '@/components/MedicationSafetyPanel';
import AlertsPanel from '@/components/AlertsPanel';
import RiskRadarChart from '@/components/RiskRadarChart';
import SepsisAlert from '@/components/SepsisAlert';
import RecommendationPanel from '@/components/RecommendationPanel';
import ClinicalTimeline from '@/components/ClinicalTimeline';
import { calculateAge, getStatusBadge, formatDate } from '@/utils/helpers';
import { dummyPatients, dummyVitals, dummyMedications, dummyAlerts, dummyLabs, dummyRecommendations, dummyTimeline } from '@/utils/dummyData';
import type {
  Patient,
  VitalSigns,
  Medication,
  ClinicalAlert,
  LabResult,
  ClinicalRecommendation,
  PatientRiskProfile,
  ClinicalTimelineEvent,
} from '@/types/clinical';

export default function PatientDetailPage() {
  const router = useRouter();
  const { id } = router.query;

  const [patient, setPatient] = useState<Patient | null>(null);
  const [vitals, setVitals] = useState<VitalSigns | null>(null);
  const [medications, setMedications] = useState<Medication[]>([]);
  const [alerts, setAlerts] = useState<ClinicalAlert[]>([]);
  const [labs, setLabs] = useState<LabResult[]>([]);
  const [recommendations, setRecommendations] = useState<ClinicalRecommendation[]>([]);
  const [riskProfile, setRiskProfile] = useState<PatientRiskProfile | null>(null);
  const [timeline, setTimeline] = useState<ClinicalTimelineEvent[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (id && typeof id === 'string') {
      fetchPatientData(id);
    }
  }, [id]);

  const fetchPatientData = async (patientId: string) => {
    setLoading(true);
    try {
      // Try dashboard endpoint first
      const dashRes = await dashboardAPI.getPatientDashboard(patientId);
      const d = dashRes.data;

      if (d.patient) setPatient(d.patient);
      if (d.latest_vitals) setVitals(d.latest_vitals);
      if (d.active_medications) setMedications(d.active_medications);
      if (d.active_alerts) setAlerts(d.active_alerts);
      if (d.recent_labs) setLabs(d.recent_labs);
      if (d.recommendations) setRecommendations(d.recommendations);
      if (d.risk_radar) setRiskProfile(d.risk_radar);

      // Fetch timeline separately
      try {
        const timelineRes = await workflowAPI.getTimeline(patientId);
        setTimeline(timelineRes.data || []);
      } catch {} // Timeline may not have data

    } catch (err) {
      console.error('Failed to fetch patient data:', err);
      // Fallback to dummy data
      const dp = dummyPatients.find(p => p.mrn === patientId || p._id === patientId);
      if (dp) {
        setPatient(dp);
        setVitals(dummyVitals[dp.mrn] || null);
        setMedications(dummyMedications[dp.mrn] || []);
        setAlerts(dummyAlerts.filter(a => a.patient_id === dp.mrn));
        setLabs(dummyLabs[dp.mrn] || []);
        setRecommendations(dummyRecommendations[dp.mrn] || []);
        setTimeline(dummyTimeline[dp.mrn] || []);
      }
    } finally {
      setLoading(false);
    }
  };

  const handleRefresh = () => {
    if (id && typeof id === 'string') {
      fetchPatientData(id);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <Activity className="w-8 h-8 text-indigo-400 animate-pulse" />
      </div>
    );
  }

  if (!patient) {
    return (
      <div className="text-center py-20">
        <p className="text-slate-400">Patient not found</p>
        <Link href="/patients" className="text-indigo-400 hover:text-indigo-300 text-sm mt-2 inline-block">
          ← Back to patients
        </Link>
      </div>
    );
  }

  return (
    <>
      <Head>
        <title>{patient.first_name} {patient.last_name} - Clinical Guardian</title>
      </Head>

      <div className="space-y-6">
        {/* Back button + Patient header */}
        <div className="flex items-center gap-4">
          <button
            onClick={() => router.back()}
            className="p-2 text-slate-400 hover:text-white hover:bg-slate-700 rounded-lg transition-colors"
          >
            <ArrowLeft className="w-5 h-5" />
          </button>
          <div className="flex-1">
            <div className="flex items-center gap-3">
              <div
                className={`w-12 h-12 rounded-full flex items-center justify-center text-lg font-bold ${
                  patient.status === 'critical'
                    ? 'bg-red-500/20 text-red-400'
                    : 'bg-indigo-500/20 text-indigo-400'
                }`}
              >
                {patient.first_name[0]}
                {patient.last_name[0]}
              </div>
              <div>
                <h1 className="text-xl font-bold text-white">
                  {patient.first_name} {patient.last_name}
                </h1>
                <div className="flex items-center gap-3 text-sm text-slate-400">
                  <span>MRN: {patient.mrn}</span>
                  <span>·</span>
                  <span>
                    {patient.date_of_birth ? `${calculateAge(patient.date_of_birth)} yrs` : ''}
                  </span>
                  <span>·</span>
                  <span>{patient.gender}</span>
                  {patient.blood_type && (
                    <>
                      <span>·</span>
                      <span className="flex items-center gap-1">
                        <Heart className="w-3 h-3 text-red-400" />
                        {patient.blood_type}
                      </span>
                    </>
                  )}
                </div>
              </div>
            </div>
          </div>
          <span className={`badge ${getStatusBadge(patient.status)}`}>
            {patient.status.replace('_', ' ')}
          </span>
        </div>

        {/* Patient Info Bar */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
          <InfoCard
            icon={MapPin}
            label="Department"
            value={patient.department || 'General'}
          />
          <InfoCard
            icon={MapPin}
            label="Room"
            value={patient.room_number || 'N/A'}
          />
          <InfoCard
            icon={User}
            label="Physician"
            value={patient.attending_physician || 'N/A'}
          />
          <InfoCard
            icon={Calendar}
            label="Admitted"
            value={patient.admission_date ? formatDate(patient.admission_date) : 'N/A'}
          />
        </div>

        {/* Sepsis Alert (shows only if risk detected) */}
        <SepsisAlert vitals={vitals} patientConditions={patient.conditions} />

        {/* Main content grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left column */}
          <div className="lg:col-span-2 space-y-6">
            <VitalsDisplay vitals={vitals} />
            <MedicationSafetyPanel
              medications={medications}
              allergies={patient.allergies}
            />
            <ClinicalTimeline events={timeline} />
          </div>

          {/* Right column */}
          <div className="space-y-6">
            <RiskRadarChart riskProfile={riskProfile} />
            <AlertsPanel alerts={alerts} onRefresh={handleRefresh} />
            <RecommendationPanel recommendations={recommendations} />

            {/* Lab Results Summary */}
            {labs.length > 0 && (
              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Recent Lab Results</h3>
                </div>
                <div className="space-y-2 max-h-64 overflow-y-auto scrollbar-thin">
                  {labs.map((lab, i) => {
                    const labId = lab._id || lab.id || `lab-${i}`;
                    return (
                      <div
                        key={labId}
                        className={`p-2.5 rounded-lg border ${
                          lab.is_abnormal
                            ? 'bg-red-500/5 border-red-500/20'
                            : 'bg-slate-700/30 border-slate-600/30'
                        }`}
                      >
                        <div className="flex items-center justify-between">
                          <span className="text-sm text-white">{lab.test_name}</span>
                          <span
                            className={`text-sm font-semibold ${
                              lab.is_abnormal ? 'text-red-400' : 'text-emerald-400'
                            }`}
                          >
                            {lab.value} {lab.unit}
                          </span>
                        </div>
                        {lab.reference_min !== undefined && lab.reference_max !== undefined && (
                          <p className="text-xs text-slate-500 mt-0.5">
                            Ref: {lab.reference_min} - {lab.reference_max} {lab.unit}
                          </p>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </>
  );
}

function InfoCard({
  icon: Icon,
  label,
  value,
}: {
  icon: React.FC<any>;
  label: string;
  value: string;
}) {
  return (
    <div className="flex items-center gap-3 p-3 bg-slate-800 border border-slate-700 rounded-lg">
      <Icon className="w-4 h-4 text-slate-400" />
      <div>
        <p className="text-xs text-slate-500">{label}</p>
        <p className="text-sm text-white font-medium">{value}</p>
      </div>
    </div>
  );
}
