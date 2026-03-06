'use client';
import React, { createContext, useContext, useState, useCallback, ReactNode } from 'react';

interface AppContextType {
  selectedPatientId: string | null;
  setSelectedPatientId: (id: string | null) => void;
  sidebarCollapsed: boolean;
  toggleSidebar: () => void;
  activeView: string;
  setActiveView: (view: string) => void;
  refreshKey: number;
  triggerRefresh: () => void;
}

const AppContext = createContext<AppContextType | undefined>(undefined);

export function AppProvider({ children }: { children: ReactNode }) {
  const [selectedPatientId, setSelectedPatientId] = useState<string | null>(null);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [activeView, setActiveView] = useState('dashboard');
  const [refreshKey, setRefreshKey] = useState(0);

  const toggleSidebar = useCallback(() => {
    setSidebarCollapsed((prev: boolean) => !prev);
  }, []);

  const triggerRefresh = useCallback(() => {
    setRefreshKey((prev: number) => prev + 1);
  }, []);

  return (
    <AppContext.Provider
      value={{
        selectedPatientId,
        setSelectedPatientId,
        sidebarCollapsed,
        toggleSidebar,
        activeView,
        setActiveView,
        refreshKey,
        triggerRefresh,
      }}
    >
      {children}
    </AppContext.Provider>
  );
}

export function useAppContext() {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useAppContext must be used within an AppProvider');
  }
  return context;
}
