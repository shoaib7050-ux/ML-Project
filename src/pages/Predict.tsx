import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Slider } from "@/components/ui/slider";
import { useState } from "react";
import { useToast } from "@/hooks/use-toast";
import { AlertCircle, CheckCircle2, TrendingUp, TrendingDown } from "lucide-react";
import { Alert, AlertDescription } from "@/components/ui/alert";

interface PredictionResult {
  prediction: "Pass" | "Fail";
  probability: number;
  confidence: "low" | "medium" | "high";
  shapValues: { feature: string; value: number }[];
  explanation: string;
}

const Predict = () => {
  const { toast } = useToast();
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<PredictionResult | null>(null);

  // Form state
  const [formData, setFormData] = useState({
    studentId: "",
    name: "",
    attendance: 75,
    studyHours: 10,
    internalMarks: 70,
    assignments: 8,
    participation: 7,
    gender: "",
    cohort: "",
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);

    // Simulate API call
    setTimeout(() => {
      // Mock prediction result
      const mockResult: PredictionResult = {
        prediction: formData.attendance >= 70 && formData.studyHours >= 8 ? "Pass" : "Fail",
        probability: formData.attendance >= 70 && formData.studyHours >= 8 ? 0.87 : 0.34,
        confidence: "high",
        shapValues: [
          { feature: "Attendance", value: formData.attendance >= 70 ? 0.25 : -0.32 },
          { feature: "Study Hours", value: formData.studyHours >= 8 ? 0.18 : -0.24 },
          { feature: "Internal Marks", value: formData.internalMarks >= 60 ? 0.15 : -0.18 },
        ],
        explanation: formData.attendance >= 70 
          ? "Strong attendance (75%) and consistent study habits are key positive indicators."
          : "Low attendance and insufficient study time are primary risk factors.",
      };

      setResult(mockResult);
      setIsLoading(false);

      toast({
        title: "Prediction Complete",
        description: `Student is predicted to ${mockResult.prediction}`,
      });
    }, 1500);
  };

  return (
    <div className="container mx-auto px-4 py-8 max-w-7xl">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold mb-2">Student Performance Predictor</h1>
        <p className="text-muted-foreground">
          Enter student data to predict academic outcomes and receive actionable insights.
        </p>
      </div>

      <div className="grid lg:grid-cols-2 gap-8">
        {/* Input Form */}
        <Card className="p-6 md:p-8 shadow-soft">
          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="space-y-2">
              <Label htmlFor="studentId">Student ID (Optional)</Label>
              <Input
                id="studentId"
                placeholder="e.g., STU12345"
                value={formData.studentId}
                onChange={(e) => setFormData({ ...formData, studentId: e.target.value })}
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="name">Student Name (Optional)</Label>
              <Input
                id="name"
                placeholder="e.g., John Doe"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="attendance">
                Attendance: {formData.attendance}%
              </Label>
              <Slider
                id="attendance"
                min={0}
                max={100}
                step={1}
                value={[formData.attendance]}
                onValueChange={(value) => setFormData({ ...formData, attendance: value[0] })}
              />
              <p className="text-xs text-muted-foreground">Percentage of classes attended</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="studyHours">
                Study Hours per Week: {formData.studyHours}
              </Label>
              <Slider
                id="studyHours"
                min={0}
                max={40}
                step={1}
                value={[formData.studyHours]}
                onValueChange={(value) => setFormData({ ...formData, studyHours: value[0] })}
              />
              <p className="text-xs text-muted-foreground">Average weekly study time outside class</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="internalMarks">
                Internal Marks: {formData.internalMarks}
              </Label>
              <Slider
                id="internalMarks"
                min={0}
                max={100}
                step={1}
                value={[formData.internalMarks]}
                onValueChange={(value) => setFormData({ ...formData, internalMarks: value[0] })}
              />
              <p className="text-xs text-muted-foreground">Mid-term exam scores</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="assignments">
                Assignments Submitted: {formData.assignments}
              </Label>
              <Slider
                id="assignments"
                min={0}
                max={10}
                step={1}
                value={[formData.assignments]}
                onValueChange={(value) => setFormData({ ...formData, assignments: value[0] })}
              />
              <p className="text-xs text-muted-foreground">Out of 10 total assignments</p>
            </div>

            <div className="space-y-2">
              <Label htmlFor="participation">
                Participation Score: {formData.participation}
              </Label>
              <Slider
                id="participation"
                min={0}
                max={10}
                step={1}
                value={[formData.participation]}
                onValueChange={(value) => setFormData({ ...formData, participation: value[0] })}
              />
              <p className="text-xs text-muted-foreground">Class engagement rating (0-10)</p>
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="gender">Gender</Label>
                <Select value={formData.gender} onValueChange={(value) => setFormData({ ...formData, gender: value })}>
                  <SelectTrigger id="gender">
                    <SelectValue placeholder="Select" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="male">Male</SelectItem>
                    <SelectItem value="female">Female</SelectItem>
                    <SelectItem value="other">Other</SelectItem>
                  </SelectContent>
                </Select>
              </div>

              <div className="space-y-2">
                <Label htmlFor="cohort">Cohort</Label>
                <Select value={formData.cohort} onValueChange={(value) => setFormData({ ...formData, cohort: value })}>
                  <SelectTrigger id="cohort">
                    <SelectValue placeholder="Select" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="2024A">2024-A</SelectItem>
                    <SelectItem value="2024B">2024-B</SelectItem>
                    <SelectItem value="2023A">2023-A</SelectItem>
                  </SelectContent>
                </Select>
              </div>
            </div>

            <Button type="submit" className="w-full" size="lg" disabled={isLoading}>
              {isLoading ? "Analyzing..." : "Predict Outcome"}
            </Button>
          </form>
        </Card>

        {/* Results Panel */}
        <div className="space-y-6">
          {result ? (
            <>
              <Card className={`p-6 shadow-medium border-2 ${result.prediction === "Pass" ? "border-success" : "border-destructive"}`}>
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-xl font-semibold">Prediction Result</h3>
                  {result.prediction === "Pass" ? (
                    <CheckCircle2 className="h-8 w-8 text-success" />
                  ) : (
                    <AlertCircle className="h-8 w-8 text-destructive" />
                  )}
                </div>

                <div className="space-y-4">
                  <div>
                    <p className="text-sm text-muted-foreground mb-1">Predicted Outcome</p>
                    <p className={`text-3xl font-bold ${result.prediction === "Pass" ? "text-success" : "text-destructive"}`}>
                      {result.prediction}
                    </p>
                  </div>

                  <div>
                    <p className="text-sm text-muted-foreground mb-1">Probability</p>
                    <p className="text-2xl font-semibold">{(result.probability * 100).toFixed(1)}%</p>
                    <div className="w-full bg-muted rounded-full h-2 mt-2">
                      <div
                        className={`h-2 rounded-full ${result.prediction === "Pass" ? "bg-success" : "bg-destructive"}`}
                        style={{ width: `${result.probability * 100}%` }}
                      />
                    </div>
                  </div>

                  <div>
                    <p className="text-sm text-muted-foreground mb-1">Confidence Level</p>
                    <span className="inline-flex items-center px-3 py-1 rounded-full text-xs font-medium bg-primary/10 text-primary">
                      {result.confidence.toUpperCase()}
                    </span>
                  </div>
                </div>
              </Card>

              <Card className="p-6 shadow-soft">
                <h3 className="text-lg font-semibold mb-4">Top Risk Factors</h3>
                <div className="space-y-3">
                  {result.shapValues.map((shap, index) => (
                    <div key={index} className="flex items-center justify-between">
                      <span className="text-sm font-medium">{shap.feature}</span>
                      <div className="flex items-center space-x-2">
                        {shap.value > 0 ? (
                          <TrendingUp className="h-4 w-4 text-success" />
                        ) : (
                          <TrendingDown className="h-4 w-4 text-destructive" />
                        )}
                        <span className={`text-sm font-semibold ${shap.value > 0 ? "text-success" : "text-destructive"}`}>
                          {shap.value > 0 ? "+" : ""}{shap.value.toFixed(2)}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </Card>

              <Alert>
                <AlertCircle className="h-4 w-4" />
                <AlertDescription>{result.explanation}</AlertDescription>
              </Alert>

              {result.prediction === "Fail" && (
                <Card className="p-6 shadow-soft bg-warning/5 border-warning">
                  <h3 className="text-lg font-semibold mb-3 flex items-center">
                    <AlertCircle className="h-5 w-5 mr-2 text-warning" />
                    Recommended Interventions
                  </h3>
                  <ul className="space-y-2 text-sm">
                    <li className="flex items-start">
                      <span className="mr-2">•</span>
                      <span>Schedule one-on-one meeting to discuss attendance barriers</span>
                    </li>
                    <li className="flex items-start">
                      <span className="mr-2">•</span>
                      <span>Recommend peer study group or tutoring sessions</span>
                    </li>
                    <li className="flex items-start">
                      <span className="mr-2">•</span>
                      <span>Create personalized study plan with 3-5 additional hours per week</span>
                    </li>
                  </ul>
                </Card>
              )}
            </>
          ) : (
            <Card className="p-8 text-center shadow-soft">
              <div className="text-muted-foreground">
                <p className="mb-2">Fill out the form and click "Predict Outcome"</p>
                <p className="text-sm">Results will appear here with detailed explanations</p>
              </div>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
};

export default Predict;
