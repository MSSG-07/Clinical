import { useState, useEffect, useCallback } from 'react';
import { patientAPI, vitalsAPI, medicationAPI, labsAPI, alertsAPI, workflowAPI, dashboardAPI } from '@/utils/api';
import type { Patient, VitalSigns, Medication, LabResult, ClinicalAlert, ClinicalRecommendation, WorkflowEvent, ClinicalTimelineEvent, HospitalMetrics, DashboardData, DashboardStats } from '@/types/clinical';

// Generic fetch hook
function useFetch<T>(fetcher: () => Promise<any>, deps: any[] = []) {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const refetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetcher();
      setData(response.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch data');
    } finally {
      setLoading(false);
    }
  }, deps);

  useEffect(() => {
    refetch();
  }, [refetch]);

  return { data, loading, error, refetch };
}

// Patient hooks
export function usePatients() {
  return useFetch<Patient[]>(() => patientAPI.getAll());
}

export function usePatient(id: string) {
  return useFetch<Patient>(() => patientAPI.getById(id), [id]);
}

// Vitals hooks
export function useVitals(patientId: string) {
  return useFetch<VitalSigns[]>(() => vitalsAPI.getByPatient(patientId), [patientId]);
}

export function useLatestVitals(patientId: string) {
  return useFetch<VitalSigns>(() => vitalsAPI.getLatest(patientId), [patientId]);
}

export function useVitalTrends(patientId: string, hours = 24) {
  return useFetch<any>(() => vitalsAPI.getTrends(patientId, hours), [patientId, hours]);
}

// Medication hooks
export function useMedications(patientId: string) {
  return useFetch<Medication[]>(() => medicationAPI.getByPatient(patientId), [patientId]);
}

// Lab hooks
export function useLabResults(patientId: string) {
  return useFetch<LabResult[]>(() => labsAPI.getByPatient(patientId), [patientId]);
}

// Alert hooks
export function useActiveAlerts() {
  return useFetch<ClinicalAlert[]>(() => alertsAPI.getActive());
}

export function usePatientAlerts(patientId: string) {
  return useFetch<ClinicalAlert[]>(() => alertsAPI.getByPatient(patientId), [patientId]);
}

export function useRecommendations(patientId: string) {
  return useFetch<ClinicalRecommendation[]>(() => alertsAPI.getRecommendations(patientId), [patientId]);
}

export function useDashboardStats() {
  return useFetch<DashboardStats>(() => alertsAPI.getDashboardStats());
}

// Workflow hooks
export function useWorkflowEvents() {
  return useFetch<WorkflowEvent[]>(() => workflowAPI.getEvents());
}

export function useClinicalTimeline(patientId: string) {
  return useFetch<ClinicalTimelineEvent[]>(() => workflowAPI.getTimeline(patientId), [patientId]);
}

export function useHospitalMetrics() {
  return useFetch<HospitalMetrics>(() => workflowAPI.getMetrics());
}

// Dashboard hook
export function usePatientDashboard(patientId: string) {
  return useFetch<DashboardData>(() => dashboardAPI.getPatientDashboard(patientId), [patientId]);
}

// Polling hook for real-time updates
export function usePolling(callback: () => void, interval = 30000) {
  useEffect(() => {
    const id = setInterval(callback, interval);
    return () => clearInterval(id);
  }, [callback, interval]);
}
