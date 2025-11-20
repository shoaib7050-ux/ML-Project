/**
 * API client for Student Performance Predictor backend
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export interface StudentFeatures {
  weekly_self_study_hours: number;
  attendance_percentage: number;
  assignments_submitted: number;
  class_participation: number;
  total_score: number;
}

export interface ShapFeature {
  feature: string;
  importance: number;
  value: number;
  impact: 'positive' | 'negative' | 'neutral';
}

export interface PredictionResponse {
  prediction: string;
  probability: number;
  confidence: number;
  explanation: string;
  shap_summary: ShapFeature[];
  timestamp: string;
}

export interface ModelInfo {
  name: string;
  version: string;
  accuracy: number;
  precision: number;
  recall: number;
  f1_score: number;
  trained_at: string;
}

export interface HistoryItem {
  features: StudentFeatures;
  prediction: PredictionResponse;
  timestamp: string;
}

class APIClient {
  private baseURL: string;

  constructor(baseURL: string = API_BASE_URL) {
    this.baseURL = baseURL;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseURL}${endpoint}`;
    
    const response = await fetch(url, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
      throw new Error(error.detail || `HTTP ${response.status}: ${response.statusText}`);
    }

    return response.json();
  }

  async predict(features: StudentFeatures): Promise<PredictionResponse> {
    return this.request<PredictionResponse>('/predict', {
      method: 'POST',
      body: JSON.stringify(features),
    });
  }

  async simulate(
    baseFeatures: StudentFeatures,
    deltaChanges: Partial<StudentFeatures>
  ): Promise<PredictionResponse> {
    return this.request<PredictionResponse>('/simulate', {
      method: 'POST',
      body: JSON.stringify({
        base_features: baseFeatures,
        delta_changes: deltaChanges,
      }),
    });
  }

  async getModels(): Promise<ModelInfo[]> {
    return this.request<ModelInfo[]>('/models');
  }

  async getHistory(limit: number = 50): Promise<HistoryItem[]> {
    return this.request<HistoryItem[]>(`/history?limit=${limit}`);
  }

  async trainModel(dataPath?: string): Promise<{ status: string; message: string }> {
    return this.request('/train', {
      method: 'POST',
      body: JSON.stringify({ data_path: dataPath }),
    });
  }

  async healthCheck(): Promise<{ status: string; model_loaded: boolean }> {
    return this.request('/health');
  }
}

export const apiClient = new APIClient();

// Demo samples for testing
export const demoSamples: Array<StudentFeatures & { description: string }> = [
  {
    weekly_self_study_hours: 25.0,
    attendance_percentage: 95.0,
    assignments_submitted: 20,
    class_participation: 9.5,
    total_score: 92.0,
    description: 'High achiever with excellent attendance and study habits',
  },
  {
    weekly_self_study_hours: 18.0,
    attendance_percentage: 85.0,
    assignments_submitted: 17,
    class_participation: 7.5,
    total_score: 78.0,
    description: 'Consistent performer with good work ethic',
  },
  {
    weekly_self_study_hours: 12.0,
    attendance_percentage: 70.0,
    assignments_submitted: 14,
    class_participation: 5.5,
    total_score: 60.0,
    description: 'Moderate effort, room for improvement',
  },
  {
    weekly_self_study_hours: 5.0,
    attendance_percentage: 45.0,
    assignments_submitted: 8,
    class_participation: 2.5,
    total_score: 35.0,
    description: 'Low engagement, needs intervention',
  },
  {
    weekly_self_study_hours: 8.0,
    attendance_percentage: 90.0,
    assignments_submitted: 15,
    class_participation: 8.0,
    total_score: 65.0,
    description: 'Present but not studying enough outside class',
  },
  {
    weekly_self_study_hours: 30.0,
    attendance_percentage: 60.0,
    assignments_submitted: 19,
    class_participation: 4.0,
    total_score: 85.0,
    description: 'Self-motivated learner, skips classes but performs well',
  },
  {
    weekly_self_study_hours: 15.0,
    attendance_percentage: 75.0,
    assignments_submitted: 15,
    class_participation: 6.0,
    total_score: 68.0,
    description: 'Borderline case, could go either way',
  },
  {
    weekly_self_study_hours: 20.0,
    attendance_percentage: 80.0,
    assignments_submitted: 16,
    class_participation: 7.0,
    total_score: 72.0,
    description: 'Showing improvement, positive trajectory',
  },
];
