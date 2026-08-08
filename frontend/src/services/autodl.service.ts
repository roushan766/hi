import apiClient from './apiClient';
import { AutoDLJobCreateRequest, AutoDLJobResponse } from '../types/autodl';

export const autodlService = {
  startJob: async (request: AutoDLJobCreateRequest): Promise<AutoDLJobResponse> => {
    const response = await apiClient.post<AutoDLJobResponse>('/autodl/jobs', request);
    return response.data;
  },
  getJobStatus: async (jobId: string): Promise<AutoDLJobResponse> => {
    const response = await apiClient.get<AutoDLJobResponse>(`/autodl/jobs/${jobId}`);
    return response.data;
  },
};