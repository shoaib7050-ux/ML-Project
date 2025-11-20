import { useState, useEffect } from "react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Download, Search, Trash2, Eye } from "lucide-react";
import { toast } from "sonner";

interface PredictionHistory {
  features: {
    weekly_self_study_hours: number;
    attendance_percentage: number;
    assignments_submitted: number;
    class_participation: number;
    total_score: number;
  };
  prediction: {
    prediction: string;
    probability: number;
    confidence: number;
  };
  timestamp: string;
}

const History = () => {
  const [history, setHistory] = useState<PredictionHistory[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState("");

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      const response = await fetch("http://localhost:8000/history?limit=100");
      if (response.ok) {
        const data = await response.json();
        setHistory(data);
      }
    } catch (error) {
      console.error("Error fetching history:", error);
      toast.error("Failed to load prediction history");
    } finally {
      setLoading(false);
    }
  };

  const getGradeBadgeColor = (grade: string) => {
    const colors: Record<string, string> = {
      A: "bg-green-500",
      B: "bg-blue-500",
      C: "bg-yellow-500",
      D: "bg-orange-500",
      F: "bg-red-500",
    };
    return colors[grade] || "bg-gray-500";
  };

  const formatDate = (timestamp: string) => {
    return new Date(timestamp).toLocaleString();
  };

  const exportToCSV = () => {
    if (history.length === 0) {
      toast.error("No data to export");
      return;
    }

    const headers = [
      "Timestamp",
      "Grade",
      "Probability",
      "Confidence",
      "Study Hours",
      "Attendance %",
      "Assignments",
      "Participation",
      "Total Score",
    ];

    const rows = history.map((item) => [
      formatDate(item.timestamp),
      item.prediction.prediction,
      (item.prediction.probability * 100).toFixed(1) + "%",
      (item.prediction.confidence * 100).toFixed(1) + "%",
      item.features.weekly_self_study_hours,
      item.features.attendance_percentage,
      item.features.assignments_submitted,
      item.features.class_participation,
      item.features.total_score,
    ]);

    const csv = [headers, ...rows].map((row) => row.join(",")).join("\n");
    const blob = new Blob([csv], { type: "text/csv" });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `prediction_history_${new Date().toISOString().split("T")[0]}.csv`;
    a.click();
    toast.success("History exported successfully");
  };

  const filteredHistory = history.filter((item) => {
    if (!searchTerm) return true;
    
    const searchLower = searchTerm.toLowerCase();
    const grade = item.prediction.prediction.toLowerCase();
    const date = formatDate(item.timestamp).toLowerCase();
    const studyHours = item.features.weekly_self_study_hours.toString();
    const attendance = item.features.attendance_percentage.toString();
    const score = item.features.total_score.toString();
    
    return (
      grade.includes(searchLower) ||
      date.includes(searchLower) ||
      studyHours.includes(searchLower) ||
      attendance.includes(searchLower) ||
      score.includes(searchLower)
    );
  });

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold mb-2">
          Prediction History
        </h1>
        <p className="text-muted-foreground">
          View and manage past student predictions with filtering options.
        </p>
      </div>

      {/* Actions Bar */}
      <div className="flex flex-col md:flex-row gap-4 mb-6">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground h-4 w-4" />
          <Input
            placeholder="Search by grade or date..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="pl-10"
          />
        </div>
        <Button onClick={exportToCSV} disabled={history.length === 0}>
          <Download className="mr-2 h-4 w-4" />
          Export CSV
        </Button>
      </div>

      {/* History Table */}
      <Card className="shadow-soft">
        {filteredHistory.length === 0 ? (
          <div className="p-8 text-center text-muted-foreground">
            <p className="text-lg mb-2">
              {history.length === 0
                ? "No prediction history yet"
                : "No results found"}
            </p>
            <p className="text-sm">
              {history.length === 0
                ? "Make your first prediction to see it here"
                : "Try a different search term"}
            </p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Date & Time</TableHead>
                  <TableHead>Grade</TableHead>
                  <TableHead>Probability</TableHead>
                  <TableHead>Confidence</TableHead>
                  <TableHead>Study Hours</TableHead>
                  <TableHead>Attendance</TableHead>
                  <TableHead>Assignments</TableHead>
                  <TableHead>Participation</TableHead>
                  <TableHead>Total Score</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filteredHistory.map((item, index) => (
                  <TableRow key={index}>
                    <TableCell className="font-medium">
                      {formatDate(item.timestamp)}
                    </TableCell>
                    <TableCell>
                      <Badge
                        className={`${getGradeBadgeColor(
                          item.prediction.prediction
                        )} text-white`}
                      >
                        {item.prediction.prediction}
                      </Badge>
                    </TableCell>
                    <TableCell>
                      {(item.prediction.probability * 100).toFixed(1)}%
                    </TableCell>
                    <TableCell>
                      {(item.prediction.confidence * 100).toFixed(1)}%
                    </TableCell>
                    <TableCell>
                      {item.features.weekly_self_study_hours}h
                    </TableCell>
                    <TableCell>
                      {item.features.attendance_percentage}%
                    </TableCell>
                    <TableCell>
                      {item.features.assignments_submitted}/20
                    </TableCell>
                    <TableCell>
                      {item.features.class_participation}/10
                    </TableCell>
                    <TableCell>{item.features.total_score}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </div>
        )}
      </Card>

      {/* Summary Stats */}
      {history.length > 0 && (
        <div className="mt-6 grid grid-cols-1 md:grid-cols-4 gap-4">
          <Card className="p-4">
            <p className="text-sm text-muted-foreground">Total Predictions</p>
            <p className="text-2xl font-bold">{history.length}</p>
          </Card>
          <Card className="p-4">
            <p className="text-sm text-muted-foreground">Average Grade</p>
            <p className="text-2xl font-bold">
              {(
                history.reduce((sum, item) => {
                  const gradeValues: Record<string, number> = {
                    A: 4,
                    B: 3,
                    C: 2,
                    D: 1,
                    F: 0,
                  };
                  return sum + (gradeValues[item.prediction.prediction] || 0);
                }, 0) / history.length
              ).toFixed(2)}
            </p>
          </Card>
          <Card className="p-4">
            <p className="text-sm text-muted-foreground">Avg Confidence</p>
            <p className="text-2xl font-bold">
              {(
                (history.reduce(
                  (sum, item) => sum + item.prediction.confidence,
                  0
                ) /
                  history.length) *
                100
              ).toFixed(1)}
              %
            </p>
          </Card>
          <Card className="p-4">
            <p className="text-sm text-muted-foreground">Latest Prediction</p>
            <p className="text-2xl font-bold">
              {history[history.length - 1]?.prediction.prediction || "N/A"}
            </p>
          </Card>
        </div>
      )}
    </div>
  );
};

export default History;
