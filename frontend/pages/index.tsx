'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import {
  Users,
  AlertTriangle,
  Activity,
  Bed,
  TrendingUp,
  Clock,
  ShieldAlert,
  Heart,
} from 'lucide-react';
import { patientAPI, alertsAPI, workflowAPI } from '@/utils/api';
import { useAppContext } from '@/context/AppContext';
import PatientOverviewPanel from '@/components/PatientOverviewPanel';
import AlertsPanel from '@/components/AlertsPanel';
import { dummyPatients, dummyAlerts, dummyHospitalMetrics } from '@/utils/dummyData';
import type { Patient, ClinicalAlert, HospitalMetrics } from '@/types/clinical';

export default function Dashboard() {
  const { refreshKey } = useAppContext();
  const [patients, setPatients] = useState<Patient[]>([]);
  const [alerts, setAlerts] = useState<ClinicalAlert[]>([]);
  const [metrics, setMetrics] = useState<HospitalMetrics | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, [refreshKey]);

  const fetchDashboardData = async () => {
    setLoading(true);
    try {
      const [patientsRes, alertsRes, metricsRes] = await Promise.allSettled([
        patientAPI.getAll(0, 20),
        alertsAPI.getActive(20),
        workflowAPI.getMetrics(),
      ]);

      const pList = patientsRes.status === 'fulfilled' ? (patientsRes.value.data?.patients || patientsRes.value.data || []) : [];
      const aList = alertsRes.status === 'fulfilled' ? (alertsRes.value.data || []) : [];
      const mData = metricsRes.status === 'fulfilled' ? metricsRes.value.data : null;

      setPatients(pList.length > 0 ? pList : dummyPatients);
      setAlerts(aList.length > 0 ? aList : dummyAlerts);
      setMetrics(mData && mData.total_patients ? mData : dummyHospitalMetrics);
    } catch (err) {
      console.error('Dashboard fetch error:', err);
      setPatients(dummyPatients);
      setAlerts(dummyAlerts);
      setMetrics(dummyHospitalMetrics);
    } finally {
      setLoading(false);
    }
  };

  const criticalPatientsCount = patients.filter((p) => p.status === 'critical').length;
  const activeAlertsCount = alerts.filter((a) => !a.acknowledged).length;
  const criticalAlertsCount = alerts.filter((a) => a.severity === 'critical' && !a.acknowledged).length;

  const statCards = [
    {
      icon: Users,
      label: 'Active Patients',
      value: patients.length,
      color: 'text-indigo-400',
      bg: 'bg-indigo-500/10',
    },
    {
      icon: ShieldAlert,
      label: 'Critical Patients',
      value: criticalPatientsCount,
      color: 'text-red-400',
      bg: 'bg-red-500/10',
    },
    {
      icon: AlertTriangle,
      label: 'Active Alerts',
      value: activeAlertsCount,
      color: 'text-yellow-400',
      bg: 'bg-yellow-500/10',
    },
    {
      icon: Heart,
      label: 'Critical Alerts',
      value: criticalAlertsCount,
      color: 'text-red-400',
      bg: 'bg-red-500/10',
      pulse: criticalAlertsCount > 0,
    },
  ];

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-center">
          <Activity className="w-8 h-8 text-indigo-400 animate-pulse mx-auto mb-3" />
          <p className="text-slate-400">Loading Clinical Dashboard...</p>
        </div>
      </div>
    );
  }

  return (
    <>
      <Head>
        <title>Clinical Guardian - Dashboard</title>
      </Head>

      <div className="space-y-6">
        {/* Page Header */}
        <div>
          <h1 className="text-2xl font-bold text-white">Clinical Dashboard</h1>
          <p className="text-slate-400 text-sm mt-1">
            Real-time overview of patient status and clinical alerts
          </p>
        </div>

        {/* Stat Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {statCards.map((stat, i) => {
            const Icon = stat.icon;
            return (
              <div key={i} className="card">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="stat-label">{stat.label}</p>
                    <p className={`stat-value ${stat.color}`}>{stat.value}</p>
                  </div>
                  <div className={`p-3 rounded-xl ${stat.bg}`}>
                    <Icon className={`w-6 h-6 ${stat.color} ${stat.pulse ? 'animate-pulse' : ''}`} />
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Patient Overview - Takes 2 columns */}
          <div className="lg:col-span-2">
            <PatientOverviewPanel patients={patients} />
          </div>

          {/* Alerts Panel - Takes 1 column */}
          <div>
            <AlertsPanel alerts={alerts} onRefresh={fetchDashboardData} />
          </div>
        </div>

        {/* Hospital Metrics */}
        {metrics && (
          <div className="card">
            <div className="card-header">
              <h3 className="card-title flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-indigo-400" />
                Hospital Metrics
              </h3>
            </div>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <MetricItem
                label="Bed Occupancy"
                value={`${metrics.bed_occupancy_rate?.toFixed(0) || 0}%`}
                icon={Bed}
              />
              <MetricItem
                label="Avg Length of Stay"
                value={`${metrics.avg_length_of_stay?.toFixed(1) || 0}d`}
                icon={Clock}
              />
              <MetricItem
                label="ER Wait Time"
                value={`${metrics.er_wait_time || 0}min`}
                icon={Activity}
              />
              <MetricItem
                label="Staff On Duty"
                value={`${metrics.staff_on_duty || 0}`}
                icon={Users}
              />
            </div>
          </div>
        )}
      </div>
    </>
  );
}

function MetricItem({
  label,
  value,
  icon: Icon,
}: {
  label: string;
  value: string;
  icon: React.FC<any>;
}) {
  return (
    <div className="flex items-center gap-3 p-3 bg-slate-700/30 rounded-lg">
      <Icon className="w-5 h-5 text-slate-400" />
      <div>
        <p className="text-lg font-semibold text-white">{value}</p>
        <p className="text-xs text-slate-400">{label}</p>
      </div>
    </div>
  );
}
