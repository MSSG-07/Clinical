'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { Bell, Activity, CheckCircle } from 'lucide-react';
import { alertsAPI } from '@/utils/api';
import { useAppContext } from '@/context/AppContext';
import AlertsPanel from '@/components/AlertsPanel';
import { dummyAlerts } from '@/utils/dummyData';
import type { ClinicalAlert } from '@/types/clinical';

export default function AlertsPage() {
  const { refreshKey } = useAppContext();
  const [alerts, setAlerts] = useState<ClinicalAlert[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAlerts();
  }, [refreshKey]);

  const fetchAlerts = async () => {
    setLoading(true);
    try {
      const res = await alertsAPI.getActive(100);
      const list = res.data || [];
      setAlerts(list.length > 0 ? list : dummyAlerts);
    } catch (err) {
      console.error('Failed to fetch alerts:', err);
      setAlerts(dummyAlerts);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <Activity className="w-8 h-8 text-indigo-400 animate-pulse" />
      </div>
    );
  }

  const criticalAlerts = alerts.filter((a) => a.severity === 'critical' && !a.acknowledged);
  const highAlerts = alerts.filter((a) => a.severity === 'high' && !a.acknowledged);
  const otherAlerts = alerts.filter(
    (a) => a.severity !== 'critical' && a.severity !== 'high' && !a.acknowledged
  );
  const acknowledgedAlerts = alerts.filter((a) => a.acknowledged);

  return (
    <>
      <Head>
        <title>Alerts - Clinical Guardian</title>
      </Head>

      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold text-white flex items-center gap-2">
            <Bell className="w-6 h-6 text-yellow-400" />
            Clinical Alerts
          </h1>
          <p className="text-slate-400 text-sm mt-1">
            {alerts.filter((a) => !a.acknowledged).length} active alerts
          </p>
        </div>

        {/* Summary stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="card border-red-500/20">
            <p className="text-2xl font-bold text-red-400">{criticalAlerts.length}</p>
            <p className="text-xs text-slate-400 mt-1">Critical</p>
          </div>
          <div className="card border-orange-500/20">
            <p className="text-2xl font-bold text-orange-400">{highAlerts.length}</p>
            <p className="text-xs text-slate-400 mt-1">High Priority</p>
          </div>
          <div className="card border-yellow-500/20">
            <p className="text-2xl font-bold text-yellow-400">{otherAlerts.length}</p>
            <p className="text-xs text-slate-400 mt-1">Medium/Low</p>
          </div>
          <div className="card border-emerald-500/20">
            <p className="text-2xl font-bold text-emerald-400">{acknowledgedAlerts.length}</p>
            <p className="text-xs text-slate-400 mt-1">Acknowledged</p>
          </div>
        </div>

        <AlertsPanel alerts={alerts} onRefresh={fetchAlerts} />
      </div>
    </>
  );
}
