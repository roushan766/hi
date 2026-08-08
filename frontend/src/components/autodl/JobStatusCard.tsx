"use client";
import React from 'react';
import { AutoDLJobResponse } from '../../types/autodl';

export const JobStatusCard: React.FC<{ job: AutoDLJobResponse }> = ({ job }) => {
  const statusColor = job.status === 'completed' ? 'text-green-600' : job.status === 'failed' ? 'text-red-600' : 'text-orange-500';
  
  return (
    <div className="mt-6 p-4 border rounded bg-white shadow-sm">
      <h2 className="text-xl font-bold mb-2 text-gray-800">DL Job Status</h2>
      <div className="space-y-1 text-gray-700">
        <p>Job ID: <span className="font-mono text-sm">{job.job_id}</span></p>
        <p>Architecture: <span className="font-bold">{job.architecture}</span></p>
        <p>Status: <span className={`font-bold ${statusColor}`}>{job.status}</span></p>
        
        {job.status === 'pending' || job.status === 'running' ? (
          <div className="text-sm text-gray-500 animate-pulse pt-2">
            GPU training in progress... Please wait.
          </div>
        ) : null}

        {job.status === 'completed' && job.metrics ? (
          <div className="mt-4 pt-4 border-t border-gray-200">
            <h3 className="font-bold mb-2 text-gray-800">Training Metrics</h3>
            <ul className="space-y-1 text-sm">
              {Object.entries(job.metrics).map(([key, value]) => (
                <li key={key} className="flex justify-between">
                  <span className="font-medium">{key}:</span>
                  <span>{String(value)}</span>
                </li>
              ))}
            </ul>
          </div>
        ) : null}
      </div>
    </div>
  );
};