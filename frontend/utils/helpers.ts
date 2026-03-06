import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import { format, formatDistanceToNow, parseISO } from 'date-fns';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatDate(dateString: string): string {
  try {
    return format(parseISO(dateString), 'MMM dd, yyyy');
  } catch {
    return dateString;
  }
}

export function formatDateTime(dateString: string): string {
  try {
    return format(parseISO(dateString), 'MMM dd, yyyy HH:mm');
  } catch {
    return dateString;
  }
}

export function formatTimeAgo(dateString: string): string {
  try {
    return formatDistanceToNow(parseISO(dateString), { addSuffix: true });
  } catch {
    return dateString;
  }
}

export function calculateAge(dateOfBirth: string): number {
  const dob = new Date(dateOfBirth);
  const today = new Date();
  let age = today.getFullYear() - dob.getFullYear();
  const m = today.getMonth() - dob.getMonth();
  if (m < 0 || (m === 0 && today.getDate() < dob.getDate())) {
    age--;
  }
  return age;
}

export function getSeverityColor(severity: string): string {
  const colors: Record<string, string> = {
    critical: 'text-red-400',
    high: 'text-orange-400',
    medium: 'text-yellow-400',
    low: 'text-blue-400',
    info: 'text-gray-400',
  };
  return colors[severity] || 'text-gray-400';
}

export function getSeverityBg(severity: string): string {
  const colors: Record<string, string> = {
    critical: 'bg-red-500/20 border-red-500/30',
    high: 'bg-orange-500/20 border-orange-500/30',
    medium: 'bg-yellow-500/20 border-yellow-500/30',
    low: 'bg-blue-500/20 border-blue-500/30',
    info: 'bg-gray-500/20 border-gray-500/30',
  };
  return colors[severity] || 'bg-gray-500/20 border-gray-500/30';
}

export function getStatusColor(status: string): string {
  const colors: Record<string, string> = {
    active: 'text-emerald-400',
    stable: 'text-blue-400',
    critical: 'text-red-400',
    under_observation: 'text-yellow-400',
    discharged: 'text-gray-400',
  };
  return colors[status] || 'text-gray-400';
}

export function getStatusBadge(status: string): string {
  const styles: Record<string, string> = {
    active: 'badge-success',
    stable: 'badge-low',
    critical: 'badge-critical',
    under_observation: 'badge-medium',
    discharged: 'badge-info',
  };
  return styles[status] || 'badge-info';
}

export function getVitalStatus(value: number, min: number, max: number): 'normal' | 'warning' | 'critical' {
  if (value >= min && value <= max) return 'normal';
  const deviation = Math.max(
    value < min ? ((min - value) / min) * 100 : 0,
    value > max ? ((value - max) / max) * 100 : 0
  );
  return deviation > 20 ? 'critical' : 'warning';
}

export function getVitalStatusClass(status: 'normal' | 'warning' | 'critical'): string {
  const classes: Record<string, string> = {
    normal: 'vital-normal',
    warning: 'vital-warning',
    critical: 'vital-critical',
  };
  return classes[status] || '';
}

export function truncate(str: string, length: number): string {
  return str.length > length ? str.substring(0, length) + '...' : str;
}
