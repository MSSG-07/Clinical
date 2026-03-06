'use client';
import React from 'react';
import {
  Activity,
  Heart,
  Thermometer,
  Wind,
  Droplets,
  TrendingUp,
  TrendingDown,
  Minus,
} from 'lucide-react';
import type { VitalSigns } from '@/types/clinical';
import { getVitalStatus, getVitalStatusClass } from '@/utils/helpers';

interface VitalsDisplayProps {
  vitals: VitalSigns | null;
  compact?: boolean;
}

const VITAL_CONFIG = [
  {
    key: 'heart_rate',
    label: 'Heart Rate',
    unit: 'bpm',
    icon: Heart,
    min: 60,
    max: 100,
    color: 'text-red-400',
  },
  {
    key: 'systolic_bp',
    label: 'Systolic BP',
    unit: 'mmHg',
    icon: Activity,
    min: 90,
    max: 140,
    color: 'text-blue-400',
  },
  {
    key: 'diastolic_bp',
    label: 'Diastolic BP',
    unit: 'mmHg',
    icon: Activity,
    min: 60,
    max: 90,
    color: 'text-cyan-400',
  },
  {
    key: 'temperature',
    label: 'Temperature',
    unit: '°C',
    icon: Thermometer,
    min: 36.1,
    max: 37.8,
    color: 'text-orange-400',
  },
  {
    key: 'respiratory_rate',
    label: 'Resp. Rate',
    unit: '/min',
    icon: Wind,
    min: 12,
    max: 20,
    color: 'text-teal-400',
  },
  {
    key: 'oxygen_saturation',
    label: 'SpO₂',
    unit: '%',
    icon: Droplets,
    min: 95,
    max: 100,
    color: 'text-indigo-400',
  },
];

export default function VitalsDisplay({ vitals, compact = false }: VitalsDisplayProps) {
  if (!vitals) {
    return (
      <div className="card">
        <div className="card-header">
          <h3 className="card-title flex items-center gap-2">
            <Activity className="w-5 h-5 text-emerald-400" />
            Vital Signs
          </h3>
        </div>
        <p className="text-slate-400 text-sm text-center py-8">No vitals recorded</p>
      </div>
    );
  }

  return (
    <div className={compact ? '' : 'card'}>
      {!compact && (
        <div className="card-header">
          <h3 className="card-title flex items-center gap-2">
            <Activity className="w-5 h-5 text-emerald-400" />
            Vital Signs
          </h3>
          <span className="text-xs text-slate-400">
            {vitals.recorded_at
              ? new Date(vitals.recorded_at).toLocaleString()
              : 'Latest'}
          </span>
        </div>
      )}

      <div className={`grid ${compact ? 'grid-cols-3 gap-2' : 'grid-cols-2 md:grid-cols-3 gap-3'}`}>
        {VITAL_CONFIG.map((config) => {
          const value = (vitals as any)[config.key];
          if (value === undefined || value === null) return null;

          const status = getVitalStatus(value, config.min, config.max);
          const statusClass = getVitalStatusClass(status);
          const Icon = config.icon;

          return (
            <div
              key={config.key}
              className={`p-3 rounded-lg bg-slate-700/30 border ${
                status === 'critical'
                  ? 'border-red-500/30'
                  : status === 'warning'
                  ? 'border-yellow-500/30'
                  : 'border-slate-600/30'
              }`}
            >
              <div className="flex items-center justify-between mb-1">
                <div className="flex items-center gap-1.5">
                  <Icon className={`w-3.5 h-3.5 ${config.color}`} />
                  <span className="text-xs text-slate-400">{config.label}</span>
                </div>
                {status === 'critical' && (
                  <span className="w-2 h-2 rounded-full bg-red-500 animate-pulse" />
                )}
              </div>
              <div className="flex items-baseline gap-1">
                <span className={`text-xl font-bold ${statusClass}`}>
                  {typeof value === 'number' ? value.toFixed(config.key === 'temperature' ? 1 : 0) : value}
                </span>
                <span className="text-xs text-slate-500">{config.unit}</span>
              </div>
              <div className="mt-1">
                <div className="h-1 bg-slate-600 rounded-full overflow-hidden">
                  <div
                    className={`h-full rounded-full transition-all ${
                      status === 'normal'
                        ? 'bg-emerald-500'
                        : status === 'warning'
                        ? 'bg-yellow-500'
                        : 'bg-red-500'
                    }`}
                    style={{
                      width: `${Math.min(
                        100,
                        Math.max(5, ((value - config.min) / (config.max - config.min)) * 100)
                      )}%`,
                    }}
                  />
                </div>
                <div className="flex justify-between mt-0.5">
                  <span className="text-[10px] text-slate-500">{config.min}</span>
                  <span className="text-[10px] text-slate-500">{config.max}</span>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
