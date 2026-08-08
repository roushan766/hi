export enum Modality {
  IMAGE = "image",
  AUDIO = "audio",
  TIME_SERIES = "time_series",
}

export enum DLArchitecture {
  CNN = "cnn",
  RNN = "rnn",
  LSTM = "lstm",
  DAE = "dae",
  DBN = "dbn",
}

export enum JobStatus {
  PENDING = "pending",
  RUNNING = "running",
  COMPLETED = "completed",
  FAILED = "failed",
}

export interface AutoDLJobCreateRequest {
  dataset_id: string;
  target_column?: string | null;
  modality: Modality;
  architecture: DLArchitecture;
  max_epochs: number;
  gpu_id: number;
}

export interface AutoDLJobResponse {
  job_id: string;
  status: JobStatus;
  architecture: DLArchitecture;
  best_model_id?: string | null;
  metrics?: Record<string, any> | null;
}