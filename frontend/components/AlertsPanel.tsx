'use client';
import React from 'react';
import {
  Bell,
  AlertTriangle,
  AlertCircle,
  Info,
  ShieldAlert,
  CheckCircle,
  ChevronRight,
} from 'lucide-react';
import Link from 'next/link';
import type { ClinicalAlert } from '@/types/clinical';
import { formatTimeAgo, getSeverityColor, getSeverityBg } from '@/utils/helpers';
import { alertsAPI } from '@/utils/api';

interface AlertsPanelProps {
  alerts: ClinicalAlert[];
  onRefresh: () => void;
}

const severityIcons: Record<string, React.FC<any>> = {
  critical: ShieldAlert,
  high: AlertTriangle,
  medium: AlertCircle,
  low: Info,
  info: Info,
};

export default function AlertsPanel({ alerts, onRefresh }: AlertsPanelProps) {
  const activeAlerts = alerts.filter((a) => !a.acknowledged);

  const handleAcknowledge = async (alertId: string) => {
    try {
      await alertsAPI.acknowledge(alertId, 'Dr. Admin');
      onRefresh();
    } catch (err) {
      console.error('Failed to acknowledge alert:', err);
    }
  };

  return (
    <div className="card">
      <div className="card-header">
        <h3 className="card-title flex items-center gap-2">
          <Bell className="w-5 h-5 text-yellow-400" />
          Clinical Alerts
          {activeAlerts.length > 0 && (
            <span className="badge badge-critical">{activeAlerts.length}</span>
          )}
        </h3>
        <Link
          href="/alerts"
          className="text-sm text-indigo-400 hover:text-indigo-300 flex items-center gap-1"
        >
          View All <ChevronRight className="w-4 h-4" />
        </Link>
      </div>

      <div className="space-y-3 max-h-96 overflow-y-auto scrollbar-thin">
        {activeAlerts.length === 0 ? (
          <div className="text-center py-8">
            <CheckCircle className="w-10 h-10 text-emerald-500/50 mx-auto mb-2" />
            <p className="text-slate-400 text-sm">No active alerts</p>
          </div>
        ) : (
          activeAlerts.map((alert) => {
            const id = alert._id || alert.id || '';
            const Icon = severityIcons[alert.severity] || Info;
            return (
              <div
                key={id}
                className={`p-3 rounded-lg border ${getSeverityBg(alert.severity)} ${
                  alert.severity === 'critical' ? 'alert-pulse' : ''
                }`}
              >
                <div className="flex items-start gap-3">
                  <Icon
                    className={`w-5 h-5 mt-0.5 flex-shrink-0 ${getSeverityColor(alert.severity)}`}
                  />
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between gap-2">
                      <p className="text-sm font-medium text-white truncate">
                        {alert.title}
                      </p>
                      <span
                        className={`badge text-xs ${
                          alert.severity === 'critical'
                            ? 'badge-critical'
                            : alert.severity === 'high'
                            ? 'badge-high'
                            : alert.severity === 'medium'
                            ? 'badge-medium'
                            : 'badge-low'
                        }`}
                      >
                        {alert.severity}
                      </span>
                    </div>
                    <p className="text-xs text-slate-400 mt-1 line-clamp-2">
                      {alert.message}
                    </p>
                    <div className="flex items-center justify-between mt-2">
                      <span className="text-xs text-slate-500">
                        {alert.created_at ? formatTimeAgo(alert.created_at) : 'Just now'}
                      </span>
                      <button
                        onClick={() => handleAcknowledge(id)}
                        className="text-xs text-indigo-400 hover:text-indigo-300 flex items-center gap-1"
                      >
                        <CheckCircle className="w-3 h-3" />
                        Acknowledge
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            );
          })
        )}
      </div>
    </div>
  );
}
