'use client';
import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { GitBranch, Activity, Bed, Clock, Users, TrendingUp } from 'lucide-react';
import { workflowAPI } from '@/utils/api';
import { useAppContext } from '@/context/AppContext';
import WorkflowMonitor from '@/components/WorkflowMonitor';
import { dummyWorkflowEvents, dummyHospitalMetrics } from '@/utils/dummyData';
import type { WorkflowEvent, HospitalMetrics } from '@/types/clinical';

export default function WorkflowPage() {
  const { refreshKey } = useAppContext();
  const [events, setEvents] = useState<WorkflowEvent[]>([]);
  const [metrics, setMetrics] = useState<HospitalMetrics | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchWorkflow();
  }, [refreshKey]);

  const fetchWorkflow = async () => {
    setLoading(true);
    try {
      const [eventsRes, metricsRes] = await Promise.allSettled([
        workflowAPI.getEvents(50),
        workflowAPI.getMetrics(),
      ]);
      const eList = eventsRes.status === 'fulfilled' ? (eventsRes.value.data || []) : [];
      const mData = metricsRes.status === 'fulfilled' ? metricsRes.value.data : null;
      setEvents(eList.length > 0 ? eList : dummyWorkflowEvents);
      setMetrics(mData && mData.total_patients ? mData : dummyHospitalMetrics);
    } catch {
      setEvents(dummyWorkflowEvents);
      setMetrics(dummyHospitalMetrics);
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

  return (
    <>
      <Head>
        <title>Workflow - Clinical Guardian</title>
      </Head>

      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold text-white flex items-center gap-2">
            <GitBranch className="w-6 h-6 text-teal-400" />
            Hospital Workflow Monitoring
          </h1>
        </div>

        {metrics && (
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="card">
              <div className="flex items-center gap-3">
                <Bed className="w-5 h-5 text-indigo-400" />
                <div>
                  <p className="text-xl font-bold text-white">{metrics.bed_occupancy_rate?.toFixed(0) || 0}%</p>
                  <p className="text-xs text-slate-400">Bed Occupancy</p>
                </div>
              </div>
            </div>
            <div className="card">
              <div className="flex items-center gap-3">
                <Clock className="w-5 h-5 text-yellow-400" />
                <div>
                  <p className="text-xl font-bold text-white">{metrics.er_wait_time || 0}min</p>
                  <p className="text-xs text-slate-400">ER Wait Time</p>
                </div>
              </div>
            </div>
            <div className="card">
              <div className="flex items-center gap-3">
                <Users className="w-5 h-5 text-emerald-400" />
                <div>
                  <p className="text-xl font-bold text-white">{metrics.staff_on_duty || 0}</p>
                  <p className="text-xs text-slate-400">Staff On Duty</p>
                </div>
              </div>
            </div>
            <div className="card">
              <div className="flex items-center gap-3">
                <TrendingUp className="w-5 h-5 text-cyan-400" />
                <div>
                  <p className="text-xl font-bold text-white">{metrics.pending_discharges || 0}</p>
                  <p className="text-xs text-slate-400">Pending Discharges</p>
                </div>
              </div>
            </div>
          </div>
        )}

        <WorkflowMonitor events={events} />
      </div>
    </>
  );
}
