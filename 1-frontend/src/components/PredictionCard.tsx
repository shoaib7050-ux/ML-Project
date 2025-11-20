import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Progress } from '@/components/ui/progress';
import { Badge } from '@/components/ui/badge';
import { PredictionResponse } from '@/lib/api';
import { TrendingUp, TrendingDown, Minus, CheckCircle2, AlertCircle } from 'lucide-react';

interface PredictionCardProps {
  prediction: PredictionResponse;
}

export function PredictionCard({ prediction }: PredictionCardProps) {
  const getPerformanceColor = (perf: string) => {
    switch (perf.toLowerCase()) {
      case 'excellent':
        return 'bg-green-500';
      case 'good':
        return 'bg-blue-500';
      case 'average':
        return 'bg-yellow-500';
      case 'poor':
        return 'bg-red-500';
      default:
        return 'bg-gray-500';
    }
  };

  const getPerformanceIcon = (perf: string) => {
    switch (perf.toLowerCase()) {
      case 'excellent':
      case 'good':
        return <CheckCircle2 className="h-5 w-5" />;
      case 'average':
        return <Minus className="h-5 w-5" />;
      case 'poor':
        return <AlertCircle className="h-5 w-5" />;
      default:
        return null;
    }
  };

  const confidencePercentage = Math.round(prediction.confidence * 100);
  const probabilityPercentage = Math.round(prediction.probability * 100);

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardHeader>
        <CardTitle className="flex items-center justify-between">
          <span>Prediction Result</span>
          <Badge className={`${getPerformanceColor(prediction.prediction)} text-white`}>
            {prediction.prediction}
          </Badge>
        </CardTitle>
        <CardDescription>
          {new Date(prediction.timestamp).toLocaleString()}
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Main Prediction */}
        <div className="flex items-center gap-4 p-4 bg-muted rounded-lg">
          <div className={`p-3 rounded-full ${getPerformanceColor(prediction.prediction)}`}>
            {getPerformanceIcon(prediction.prediction)}
          </div>
          <div className="flex-1">
            <h3 className="font-semibold text-lg">Predicted Performance</h3>
            <p className="text-2xl font-bold">{prediction.prediction}</p>
          </div>
        </div>

        {/* Probability */}
        <div className="space-y-2">
          <div className="flex justify-between items-center">
            <Label>Probability</Label>
            <span className="text-sm font-medium">{probabilityPercentage}%</span>
          </div>
          <Progress value={probabilityPercentage} className="h-2" />
        </div>

        {/* Confidence */}
        <div className="space-y-2">
          <div className="flex justify-between items-center">
            <Label>Confidence Score</Label>
            <span className="text-sm font-medium">{confidencePercentage}%</span>
          </div>
          <Progress value={confidencePercentage} className="h-2" />
          <p className="text-xs text-muted-foreground">
            {confidencePercentage > 70
              ? 'High confidence in prediction'
              : confidencePercentage > 40
              ? 'Moderate confidence'
              : 'Low confidence - borderline case'}
          </p>
        </div>

        {/* Explanation */}
        <div className="p-4 bg-blue-50 dark:bg-blue-950 rounded-lg border border-blue-200 dark:border-blue-800">
          <h4 className="font-semibold mb-2 text-blue-900 dark:text-blue-100">Explanation</h4>
          <p className="text-sm text-blue-800 dark:text-blue-200">{prediction.explanation}</p>
        </div>

        {/* SHAP Summary */}
        {prediction.shap_summary && prediction.shap_summary.length > 0 && (
          <div className="space-y-3">
            <h4 className="font-semibold">Key Influencing Factors</h4>
            {prediction.shap_summary.map((feature, idx) => (
              <div key={idx} className="space-y-1">
                <div className="flex justify-between items-center text-sm">
                  <span className="font-medium capitalize">
                    {feature.feature.replace(/_/g, ' ')}
                  </span>
                  <div className="flex items-center gap-2">
                    <span className="text-muted-foreground">
                      Value: {feature.value.toFixed(1)}
                    </span>
                    {feature.impact === 'positive' ? (
                      <TrendingUp className="h-4 w-4 text-green-500" />
                    ) : feature.impact === 'negative' ? (
                      <TrendingDown className="h-4 w-4 text-red-500" />
                    ) : (
                      <Minus className="h-4 w-4 text-gray-500" />
                    )}
                  </div>
                </div>
                <Progress
                  value={feature.importance * 100}
                  className="h-1.5"
                />
              </div>
            ))}
          </div>
        )}
      </CardContent>
    </Card>
  );
}

function Label({ children }: { children: React.ReactNode }) {
  return <span className="text-sm font-medium">{children}</span>;
}
