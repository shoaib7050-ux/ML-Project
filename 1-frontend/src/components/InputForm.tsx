import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { StudentFeatures } from '@/lib/api';
import { Loader2 } from 'lucide-react';

interface InputFormProps {
  onSubmit: (features: StudentFeatures) => void;
  isLoading?: boolean;
  initialValues?: Partial<StudentFeatures>;
}

export function InputForm({ onSubmit, isLoading = false, initialValues }: InputFormProps) {
  const [features, setFeatures] = useState<StudentFeatures>({
    weekly_self_study_hours: initialValues?.weekly_self_study_hours ?? 12.0,
    attendance_percentage: initialValues?.attendance_percentage ?? 75.0,
    assignments_submitted: initialValues?.assignments_submitted ?? 15,
    class_participation: initialValues?.class_participation ?? 7.0,
    total_score: initialValues?.total_score ?? 70.0,
  });

  const [errors, setErrors] = useState<Partial<Record<keyof StudentFeatures, string>>>({});

  const validateField = (name: keyof StudentFeatures, value: number): string | null => {
    const validations: Record<keyof StudentFeatures, { min: number; max: number; label: string; step: number }> = {
      weekly_self_study_hours: { min: 0, max: 40, label: 'Weekly Self-Study Hours', step: 0.1 },
      attendance_percentage: { min: 0, max: 100, label: 'Attendance Percentage', step: 0.1 },
      assignments_submitted: { min: 0, max: 20, label: 'Assignments Submitted', step: 1 },
      class_participation: { min: 0, max: 10, label: 'Class Participation', step: 0.1 },
      total_score: { min: 0, max: 100, label: 'Total Score', step: 0.1 },
    };

    const validation = validations[name];
    if (isNaN(value)) {
      return `${validation.label} must be a valid number`;
    }
    if (value < validation.min || value > validation.max) {
      return `${validation.label} must be between ${validation.min} and ${validation.max}`;
    }
    return null;
  };

  const handleChange = (name: keyof StudentFeatures, value: string) => {
    // Parse as float and ensure it's a number, not a string
    const numValue = value === '' ? 0 : parseFloat(value);
    
    // Store as actual number type
    setFeatures((prev) => ({ ...prev, [name]: numValue }));
    
    const error = validateField(name, numValue);
    setErrors((prev) => ({ ...prev, [name]: error || undefined }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    
    // Validate all fields
    const newErrors: Partial<Record<keyof StudentFeatures, string>> = {};
    let hasErrors = false;

    (Object.keys(features) as Array<keyof StudentFeatures>).forEach((key) => {
      const error = validateField(key, features[key]);
      if (error) {
        newErrors[key] = error;
        hasErrors = true;
      }
    });

    setErrors(newErrors);

    if (!hasErrors) {
      onSubmit(features);
    }
  };

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardHeader>
        <CardTitle>Student Information</CardTitle>
        <CardDescription>
          Enter student data to predict academic performance
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-2">
              <Label htmlFor="attendance_percentage">
                Attendance Percentage
                <span className="text-muted-foreground text-sm ml-2">0-100</span>
              </Label>
              <Input
                id="attendance_percentage"
                type="number"
                min="0"
                max="100"
                step="0.1"
                placeholder="e.g., 75.5"
                value={features.attendance_percentage}
                onChange={(e) => handleChange('attendance_percentage', e.target.value)}
                className={errors.attendance_percentage ? 'border-red-500' : ''}
              />
              <p className="text-xs text-muted-foreground">
                Enter percentage of classes attended (0.0 to 100.0)
              </p>
              {errors.attendance_percentage && (
                <p className="text-sm text-red-500">{errors.attendance_percentage}</p>
              )}
            </div>

            <div className="space-y-2">
              <Label htmlFor="weekly_self_study_hours">
                Weekly Self-Study Hours
                <span className="text-muted-foreground text-sm ml-2">0-40</span>
              </Label>
              <Input
                id="weekly_self_study_hours"
                type="number"
                min="0"
                max="40"
                step="0.1"
                placeholder="e.g., 12.0"
                value={features.weekly_self_study_hours}
                onChange={(e) => handleChange('weekly_self_study_hours', e.target.value)}
                className={errors.weekly_self_study_hours ? 'border-red-500' : ''}
              />
              <p className="text-xs text-muted-foreground">
                Hours spent studying per week outside class (0.0 to 40.0)
              </p>
              {errors.weekly_self_study_hours && (
                <p className="text-sm text-red-500">{errors.weekly_self_study_hours}</p>
              )}
            </div>

            <div className="space-y-2">
              <Label htmlFor="assignments_submitted">
                Assignments Submitted
                <span className="text-muted-foreground text-sm ml-2">0-20</span>
              </Label>
              <Input
                id="assignments_submitted"
                type="number"
                min="0"
                max="20"
                step="1"
                placeholder="e.g., 15"
                value={features.assignments_submitted}
                onChange={(e) => handleChange('assignments_submitted', e.target.value)}
                className={errors.assignments_submitted ? 'border-red-500' : ''}
              />
              <p className="text-xs text-muted-foreground">
                Number of assignments submitted out of 20 total
              </p>
              {errors.assignments_submitted && (
                <p className="text-sm text-red-500">{errors.assignments_submitted}</p>
              )}
            </div>

            <div className="space-y-2">
              <Label htmlFor="class_participation">
                Class Participation Score
                <span className="text-muted-foreground text-sm ml-2">0-10</span>
              </Label>
              <Input
                id="class_participation"
                type="number"
                min="0"
                max="10"
                step="0.1"
                placeholder="e.g., 7.0"
                value={features.class_participation}
                onChange={(e) => handleChange('class_participation', e.target.value)}
                className={errors.class_participation ? 'border-red-500' : ''}
              />
              <p className="text-xs text-muted-foreground">
                Engagement and participation rating (0.0 to 10.0)
              </p>
              {errors.class_participation && (
                <p className="text-sm text-red-500">{errors.class_participation}</p>
              )}
            </div>

            <div className="space-y-2">
              <Label htmlFor="total_score">
                Total Score
                <span className="text-muted-foreground text-sm ml-2">0-100</span>
              </Label>
              <Input
                id="total_score"
                type="number"
                min="0"
                max="100"
                step="0.1"
                placeholder="e.g., 70.0"
                value={features.total_score}
                onChange={(e) => handleChange('total_score', e.target.value)}
                className={errors.total_score ? 'border-red-500' : ''}
              />
              <p className="text-xs text-muted-foreground">
                Overall academic score or grade (0.0 to 100.0)
              </p>
              {errors.total_score && (
                <p className="text-sm text-red-500">{errors.total_score}</p>
              )}
            </div>
          </div>

          <Button type="submit" className="w-full" disabled={isLoading}>
            {isLoading ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Predicting...
              </>
            ) : (
              'Predict Performance'
            )}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
