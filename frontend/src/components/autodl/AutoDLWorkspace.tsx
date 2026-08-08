"use client";
import React, { useState } from 'react';
import { useAutoDLJob } from '../../hooks/useAutoDLJob';
import { DLArchitectureSelector } from './DLArchitectureSelector';
import { JobStatusCard } from './JobStatusCard';
import { Modality, DLArchitecture } from '../../types/autodl';

export const AutoDLWorkspace: React.FC = () => {
  const { job, startTraining } = useAutoDLJob();
  
  const [modality, setModality] = useState<Modality>(Modality.IMAGE);
  const [architecture, setArchitecture] = useState<DLArchitecture>(DLArchitecture.CNN);
  const [epochs, setEpochs] = useState(50);
  const [gpuId, setGpuId] = useState(0);

  const handleTrain = () => {
    startTraining({
      dataset_id: "ds_gpu_dataset_001",
      target_column: architecture === DLArchitecture.DAE || architecture === DLArchitecture.DBN ? null : "label",
      modality,
      architecture,
      max_epochs: epochs,
      gpu_id: gpuId
    });
  };

  return (
    <div className="p-8 max-w-4xl mx-auto bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold mb-8 text-gray-900">AutoDL Workspace</h1>
      
      <div className="p-6 bg-white rounded-lg shadow-md border border-gray-200">
        <h2 className="text-xl font-bold mb-4 text-gray-800">Configure Deep Learning Job</h2>
        
        <DLArchitectureSelector 
          modality={modality} 
          architecture={architecture} 
          onModalityChange={setModality} 
          onArchChange={setArchitecture} 
        />

        <div className="grid grid-cols-2 gap-4 mb-6">
          <div>
            <label className="block text-sm font-medium mb-1 text-gray-700">Max Epochs</label>
            <input 
              type="number" 
              value={epochs} 
              onChange={(e) => setEpochs(Number(e.target.value))} 
              min="1" 
              max="1000"
              className="w-full p-2 border rounded bg-white text-gray-900"
            />
          </div>
          <div>
            <label className="block text-sm font-medium mb-1 text-gray-700">GPU ID (0-7)</label>
            <input 
              type="number" 
              value={gpuId} 
              onChange={(e) => setGpuId(Number(e.target.value))} 
              min="0" 
              max="7"
              className="w-full p-2 border rounded bg-white text-gray-900"
            />
          </div>
        </div>

        <button 
          onClick={handleTrain} 
          className="w-full bg-indigo-600 text-white px-4 py-3 rounded font-bold hover:bg-indigo-700 transition-colors"
        >
          Dispatch to GPU Queue
        </button>
      </div>

      {job && <JobStatusCard job={job} />}
    </div>
  );
};