"use client";
import { useState, useEffect } from 'react';
import { autodlService } from '../services/autodl.service';
import { AutoDLJobCreateRequest, AutoDLJobResponse } from '../types/autodl';

export const useAutoDLJob = () => {
  const [job, setJob] = useState<AutoDLJobResponse | null>(null);
  const [isPolling, setIsPolling] = useState(false);

  const startTraining = async (request: AutoDLJobCreateRequest) => {
    const newJob = await autodlService.startJob(request);
    setJob(newJob);
    setIsPolling(true);
  };

  useEffect(() => {
    let interval: NodeJS.Timeout;
    if (isPolling && job?.job_id) {
      interval = setInterval(async () => {
        try {
          const statusRes = await autodlService.getJobStatus(job.job_id);
          setJob(statusRes);
          if (statusRes.status === 'completed' || statusRes.status === 'failed') {
            setIsPolling(false);
          }
        } catch (error) {
          console.error('Polling error:', error);
          setIsPolling(false);
        }
      }, 5000); // Poll every 5 seconds
    }
    return () => clearInterval(interval);
  }, [isPolling, job]);

  return { job, startTraining };
};