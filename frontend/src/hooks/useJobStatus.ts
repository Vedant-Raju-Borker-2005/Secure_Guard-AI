import { useEffect, useState } from 'react';
import { api } from '../api/client';

export function useJobStatus(jobId: number | null) {
  const [job, setJob] = useState<any>(null);
  
  useEffect(() => {
    if (!jobId) return;
    
    const fetchStatus = async () => {
      try {
        const { data } = await api.get(`/jobs/${jobId}`);
        setJob(data);
        if (['COMPLETED', 'FAILED'].includes(data.status)) {
            return true;
        }
      } catch (err) {
        console.error("Failed to fetch job", err);
      }
      return false;
    };
    
    // Initial fetch
    fetchStatus();

    const t = setInterval(async () => {
      const isDone = await fetchStatus();
      if (isDone) clearInterval(t);
    }, 2000);
    
    return () => clearInterval(t);
  }, [jobId]);
  
  return job;
}
