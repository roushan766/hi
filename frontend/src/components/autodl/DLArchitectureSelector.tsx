"use client";
import React from 'react';
import { Modality, DLArchitecture } from '../../types/autodl';

interface Props {
  modality: Modality;
  architecture: DLArchitecture;
  onModalityChange: (m: Modality) => void;
  onArchChange: (a: DLArchitecture) => void;
}

export const DLArchitectureSelector: React.FC<Props> = ({ modality, architecture, onModalityChange, onArchChange }) => {
  return (
    <div className="grid grid-cols-2 gap-4 mb-4">
      <div>
        <label className="block text-sm font-medium mb-1 text-gray-700">Data Modality</label>
        <select 
          value={modality} 
          onChange={(e) => onModalityChange(e.target.value as Modality)} 
          className="w-full p-2 border rounded bg-white text-gray-900"
        >
          <option value={Modality.IMAGE}>Image (Spatial)</option>
          <option value={Modality.AUDIO}>Audio (Spatial)</option>
          <option value={Modality.TIME_SERIES}>Time Series (Sequential)</option>
        </select>
      </div>
      <div>
        <label className="block text-sm font-medium mb-1 text-gray-700">DL Architecture</label>
        <select 
          value={architecture} 
          onChange={(e) => onArchChange(e.target.value as DLArchitecture)} 
          className="w-full p-2 border rounded bg-white text-gray-900"
        >
          <option value={DLArchitecture.CNN}>CNN (Convolutional Neural Network)</option>
          <option value={DLArchitecture.RNN}>RNN (Recurrent Neural Network)</option>
          <option value={DLArchitecture.LSTM}>LSTM (Long Short-Term Memory)</option>
          <option value={DLArchitecture.DAE}>DAE (Denoising Autoencoder)</option>
          <option value={DLArchitecture.DBN}>DBN (Deep Belief Network)</option>
        </select>
      </div>
    </div>
  );
};