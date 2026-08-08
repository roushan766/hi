from enum import Enum

class Modality(str, Enum):
    IMAGE = "image"
    AUDIO = "audio"
    TIME_SERIES = "time_series"
    # Text/NLP is explicitly excluded here; routed to autonlp instead

class DLArchitecture(str, Enum):
    CNN = "cnn"        # Best for Image/Audio spatial data
    RNN = "rnn"        # Best for Time-Series sequential data
    LSTM = "lstm"      # Best for Time-Series long-term dependencies
    DAE = "dae"        # Denoising Autoencoder (unsupervised)
    DBN = "dbn"        # Deep Belief Network (unsupervised/supervised)

class JobStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

# Queue names for shared/queues integration
DL_TRAINING_QUEUE = "autodl_gpu_training_queue"