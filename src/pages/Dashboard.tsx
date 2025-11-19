import React, { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Alert, AlertDescription } from '@/components/ui/alert';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import {
  Users,
  TrendingUp,
  AlertTriangle,
  CheckCircle2,
  Upload,
  Download,
  Mail,
  UserPlus,
  Calendar,
  Search,
  BarChart3,
  Loader2,
} from 'lucide-react';
import { useToast } from '@/hooks/use-toast';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { apiClient } from '@/lib/api';

interface KPIs {
  total_students: number;
  pass_count: number;
  pass_rate: number;
  at_risk_count: number;
  at_risk_rate: number;
  avg_total_score: number;
  avg_attendance: number;
  avg_study_hours: number;
  avg_participation: number;
  avg_confidence: number;
  low_confidence_count: number;
  grade_distribution: Record<string, number>;
  risk_distribution: Record<string, number>;
}

interface AtRiskStudent {
  student_id: string;
  name: string;
  email: string;
  predicted_grade: string;
  confidence: number;
  risk_level: string;
  risk_reasons: string;
  recommendations: string;
  weekly_self_study_hours: number;
  attendance_percentage: number;
  assignments_submitted: number;
  class_participation: number;
  total_score: number;
  cohort: string;
  module: string;
}

const Dashboard = () => {
  const { toast } = useToast();
  const [isUploading, setIsUploading] = useState(false);
  const [kpis, setKpis] = useState<KPIs | null>(null);
  const [atRiskStudents, setAtRiskStudents] = useState<AtRiskStudent[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [showUploadDialog, setShowUploadDialog] = useState(false);
  const [googleSheetsUrl, setGoogleSheetsUrl] = useState('');
  const [uploadMethod, setUploadMethod] = useState<'csv' | 'sheets'>('csv');
  const [hasData, setHasData] = useState(false);

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    if (!file.name.endsWith('.csv')) {
      toast({
        title: 'Invalid File',
        description: 'Please upload a CSV file',
        variant: 'destructive',
      });
      return;
    }

    setIsUploading(true);
    setIsLoading(true);

    try {
      const text = await file.text();
      await processCSVData(text);
      
      toast({
        title: 'Success!',
        description: `Processed ${file.name} successfully`,
      });
      setShowUploadDialog(false);
    } catch (error) {
      toast({
        title: 'Error',
        description: error instanceof Error ? error.message : 'Failed to process file',
        variant: 'destructive',
      });
    } finally {
      setIsUploading(false);
      setIsLoading(false);
    }
  };

  const handleGoogleSheetsImport = async () => {
    if (!googleSheetsUrl) {
      toast({
        title: 'Error',
        description: 'Please enter a Google Sheets URL',
        variant: 'destructive',
      });
      return;
    }

    setIsUploading(true);
    setIsLoading(true);

    try {
      // Extract spreadsheet ID from URL
      const match = googleSheetsUrl.match(/\/d\/([a-zA-Z0-9-_]+)/);
      if (!match) {
        throw new Error('Invalid Google Sheets URL. Please copy the full URL from your browser.');
      }
      
      const spreadsheetId = match[1];
      
      // Extract gid (sheet ID) if present
      const gidMatch = googleSheetsUrl.match(/[#&]gid=([0-9]+)/);
      const gid = gidMatch ? gidMatch[1] : '0';
      
      // Use CORS proxy to fetch the CSV
      const csvUrl = `https://docs.google.com/spreadsheets/d/${spreadsheetId}/export?format=csv&gid=${gid}`;
      const proxyUrl = `https://api.allorigins.win/raw?url=${encodeURIComponent(csvUrl)}`;
      
      console.log('Fetching from:', proxyUrl);
      
      const response = await fetch(proxyUrl);
      if (!response.ok) {
        throw new Error('Failed to fetch Google Sheets data. Make sure the sheet is publicly accessible.');
      }
      
      const text = await response.text();
      
      if (!text || text.trim().length === 0) {
        throw new Error('The Google Sheet appears to be empty.');
      }
      
      await processCSVData(text);
      
      toast({
        title: 'Success!',
        description: 'Imported data from Google Sheets successfully',
      });
      setShowUploadDialog(false);
      setGoogleSheetsUrl('');
    } catch (error) {
      console.error('Google Sheets import error:', error);
      toast({
        title: 'Error',
        description: error instanceof Error ? error.message : 'Failed to import from Google Sheets. Make sure the sheet is publicly accessible.',
        variant: 'destructive',
      });
    } finally {
      setIsUploading(false);
      setIsLoading(false);
    }
  };

  const processCSVData = async (csvText: string) => {
    const lines = csvText.trim().split('\n');
    const headers = lines[0].split(',').map(h => h.trim().toLowerCase());
    
    console.log('CSV Headers:', headers);
    console.log('Total lines:', lines.length);
    
    // Validate required columns
    const requiredFields = ['weekly_self_study_hours', 'attendance_percentage', 'assignments_submitted', 'class_participation', 'total_score'];
    const missingFields = requiredFields.filter(field => !headers.includes(field));
    
    if (missingFields.length > 0) {
      throw new Error(`Missing required columns: ${missingFields.join(', ')}`);
    }

    // Note: We'll check backend connectivity when making the first prediction

    const students: AtRiskStudent[] = [];
    const predictions: { prediction: string; confidence: number }[] = [];
    let successCount = 0;
    let errorCount = 0;
    let firstError: Error | null = null;

    // Process each student row
    for (let i = 1; i < lines.length; i++) {
      const values = lines[i].split(',').map(v => v.trim());
      if (values.length < headers.length) continue;

      const studentData: any = {};
      headers.forEach((header, index) => {
        studentData[header] = values[index];
      });

      // Extract student features
      const features = {
        weekly_self_study_hours: parseFloat(studentData.weekly_self_study_hours) || 0,
        attendance_percentage: parseFloat(studentData.attendance_percentage) || 0,
        assignments_submitted: parseInt(studentData.assignments_submitted) || 0,
        class_participation: parseFloat(studentData.class_participation) || 0,
        total_score: parseFloat(studentData.total_score) || 0,
      };

      // Get prediction from API
      try {
        if (i === 1) {
          console.log('API Base URL:', import.meta.env.VITE_API_URL || 'http://localhost:8000');
        }
        console.log(`Processing student ${i}:`, features);
        const prediction = await apiClient.predict(features);
        
        if (prediction) {
          predictions.push({
            prediction: prediction.prediction,
            confidence: prediction.confidence,
          });

          // Determine risk level
          let riskLevel = 'Low';
          if (prediction.prediction === 'Poor' || prediction.prediction === 'Fail') {
            riskLevel = 'High';
          } else if (prediction.prediction === 'Average' || prediction.prediction === 'C') {
            riskLevel = 'Medium';
          }

          // Generate risk reasons
          const riskReasons = [];
          if (features.attendance_percentage < 70) riskReasons.push(`Low attendance (${features.attendance_percentage.toFixed(1)}%)`);
          if (features.weekly_self_study_hours < 10) riskReasons.push(`Insufficient study hours (${features.weekly_self_study_hours.toFixed(1)}h/week)`);
          if (features.assignments_submitted < 12) riskReasons.push(`Low assignment completion (${features.assignments_submitted}/20)`);
          if (features.class_participation < 5) riskReasons.push(`Low participation (${features.class_participation.toFixed(1)}/10)`);
          if (features.total_score < 60) riskReasons.push(`Low total score (${features.total_score.toFixed(1)})`);

          // Generate recommendations
          const recommendations = [];
          if (features.attendance_percentage < 70) recommendations.push('Improve attendance');
          if (features.weekly_self_study_hours < 10) recommendations.push('Increase study time');
          if (features.assignments_submitted < 12) recommendations.push('Complete more assignments');
          if (features.class_participation < 5) recommendations.push('Participate more in class');
          if (features.total_score < 60) recommendations.push('Seek tutoring support');

          students.push({
            student_id: studentData.student_id || `STU${String(i).padStart(3, '0')}`,
            name: studentData.name || studentData.student_name || studentData.full_name || `Student ${i}`,
            email: studentData.email || studentData.student_email || `student${i}@example.com`,
            predicted_grade: prediction.prediction,
            confidence: prediction.confidence,
            risk_level: riskLevel,
            risk_reasons: riskReasons.join(', ') || 'No major risk factors',
            recommendations: recommendations.join(', ') || 'Continue current performance',
            weekly_self_study_hours: features.weekly_self_study_hours,
            attendance_percentage: features.attendance_percentage,
            assignments_submitted: features.assignments_submitted,
            class_participation: features.class_participation,
            total_score: features.total_score,
            cohort: studentData.cohort || '2024-A',
            module: studentData.module || studentData.course || 'General',
          });
          successCount++;
        }
      } catch (error) {
        console.error('Prediction error for student:', studentData, error);
        if (!firstError && error instanceof Error) {
          firstError = error;
        }
        errorCount++;
      }
    }

    console.log(`Processed ${successCount} students successfully, ${errorCount} errors`);

    // Calculate KPIs
    const totalStudents = students.length;
    const passCount = students.filter(s => 
      !['Poor', 'Fail', 'F', 'D'].includes(s.predicted_grade)
    ).length;
    const atRiskCount = students.filter(s => 
      s.risk_level === 'High' || s.risk_level === 'Medium'
    ).length;

    const gradeDistribution: Record<string, number> = {};
    students.forEach(s => {
      gradeDistribution[s.predicted_grade] = (gradeDistribution[s.predicted_grade] || 0) + 1;
    });

    const riskDistribution: Record<string, number> = {
      'High': students.filter(s => s.risk_level === 'High').length,
      'Medium': students.filter(s => s.risk_level === 'Medium').length,
      'Low': students.filter(s => s.risk_level === 'Low').length,
    };

    const calculatedKPIs: KPIs = {
      total_students: totalStudents,
      pass_count: passCount,
      pass_rate: totalStudents > 0 ? (passCount / totalStudents) * 100 : 0,
      at_risk_count: atRiskCount,
      at_risk_rate: totalStudents > 0 ? (atRiskCount / totalStudents) * 100 : 0,
      avg_total_score: students.reduce((sum, s) => sum + s.total_score, 0) / totalStudents,
      avg_attendance: students.reduce((sum, s) => sum + s.attendance_percentage, 0) / totalStudents,
      avg_study_hours: students.reduce((sum, s) => sum + s.weekly_self_study_hours, 0) / totalStudents,
      avg_participation: students.reduce((sum, s) => sum + s.class_participation, 0) / totalStudents,
      avg_confidence: students.reduce((sum, s) => sum + s.confidence, 0) / totalStudents,
      low_confidence_count: students.filter(s => s.confidence < 0.7).length,
      grade_distribution: gradeDistribution,
      risk_distribution: riskDistribution,
    };

    if (students.length === 0) {
      let errorMsg = `No students were successfully processed (${errorCount} errors out of ${lines.length - 1} rows).`;
      
      if (firstError) {
        errorMsg += `\n\nFirst error: ${firstError.message}`;
      }
      
      errorMsg += `\n\nCommon solutions:
1. Make sure backend is running on port 8000
2. Train the model: cd ml && python train.py
3. Check browser console (F12) for details
4. Verify CSV column names match exactly`;
      
      throw new Error(errorMsg);
    }

    console.log('Setting KPIs:', calculatedKPIs);
    console.log('Total students processed:', students.length);

    setKpis(calculatedKPIs);
    setAtRiskStudents(students.filter(s => s.risk_level !== 'Low'));
    setHasData(true);

    // Store in localStorage for persistence
    localStorage.setItem('dashboard_kpis', JSON.stringify(calculatedKPIs));
    localStorage.setItem('dashboard_students', JSON.stringify(students));
  };

  // Load data from localStorage on mount
  React.useEffect(() => {
    const savedKPIs = localStorage.getItem('dashboard_kpis');
    const savedStudents = localStorage.getItem('dashboard_students');
    
    if (savedKPIs && savedStudents) {
      setKpis(JSON.parse(savedKPIs));
      setAtRiskStudents(JSON.parse(savedStudents).filter((s: AtRiskStudent) => s.risk_level !== 'Low'));
      setHasData(true);
    }
  }, []);

  const handleExportCSV = () => {
    if (!kpis || atRiskStudents.length === 0) return;

    const csvContent = [
      ['Student ID', 'Name', 'Email', 'Predicted Grade', 'Risk Level', 'Attendance %', 'Assignments', 'Study Hours', 'Participation', 'Total Score', 'Recommendations'].join(','),
      ...atRiskStudents.map(s => [
        s.student_id,
        s.name,
        s.email,
        s.predicted_grade,
        s.risk_level,
        s.attendance_percentage.toFixed(1),
        s.assignments_submitted,
        s.weekly_self_study_hours.toFixed(1),
        s.class_participation.toFixed(1),
        s.total_score.toFixed(1),
        `"${s.recommendations}"`
      ].join(','))
    ].join('\n');

    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `at-risk-students-${new Date().toISOString().split('T')[0]}.csv`;
    a.click();
    window.URL.revokeObjectURL(url);

    toast({
      title: 'Export Successful',
      description: 'At-risk students data exported to CSV',
    });
  };

  const handleClearData = () => {
    localStorage.removeItem('dashboard_kpis');
    localStorage.removeItem('dashboard_students');
    setKpis(null);
    setAtRiskStudents([]);
    setHasData(false);
    toast({
      title: 'Data Cleared',
      description: 'All dashboard data has been cleared',
    });
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-8 flex justify-between items-start">
        <div>
          <h1 className="text-3xl md:text-4xl font-bold mb-2">Analytics Dashboard</h1>
          <p className="text-muted-foreground">
            Comprehensive overview of student performance and risk factors
          </p>
        </div>
        <div className="flex gap-2">
          {hasData && (
            <>
              <Button variant="outline" onClick={handleExportCSV}>
                <Download className="h-4 w-4 mr-2" />
                Export CSV
              </Button>
              <Button variant="outline" onClick={handleClearData}>
                Clear Data
              </Button>
            </>
          )}
          <Dialog open={showUploadDialog} onOpenChange={setShowUploadDialog}>
            <DialogTrigger asChild>
              <Button>
                <Upload className="h-4 w-4 mr-2" />
                {hasData ? 'Upload New Data' : 'Upload Data'}
              </Button>
            </DialogTrigger>
            <DialogContent className="sm:max-w-[600px]">
              <DialogHeader>
                <DialogTitle>Upload Student Data</DialogTitle>
                <DialogDescription>
                  Upload a CSV file or import from Google Sheets to analyze student performance
                </DialogDescription>
              </DialogHeader>
              
              <Tabs value={uploadMethod} onValueChange={(v) => setUploadMethod(v as 'csv' | 'sheets')}>
                <TabsList className="grid w-full grid-cols-2">
                  <TabsTrigger value="csv">CSV File</TabsTrigger>
                  <TabsTrigger value="sheets">Google Sheets</TabsTrigger>
                </TabsList>
                
                <TabsContent value="csv" className="space-y-4">
                  <Alert>
                    <AlertDescription>
                      <strong>Required columns:</strong> weekly_self_study_hours, attendance_percentage, assignments_submitted, class_participation, total_score
                      <br />
                      <strong>Optional columns:</strong> student_id, name, student_name, full_name, email, student_email, cohort, module
                    </AlertDescription>
                  </Alert>
                  
                  <div className="grid w-full max-w-sm items-center gap-1.5">
                    <Label htmlFor="csv-upload">Choose CSV File</Label>
                    <Input
                      id="csv-upload"
                      type="file"
                      accept=".csv"
                      onChange={handleFileUpload}
                      disabled={isUploading}
                    />
                  </div>
                  
                  {isUploading && (
                    <div className="flex items-center gap-2 text-sm text-muted-foreground">
                      <Loader2 className="h-4 w-4 animate-spin" />
                      Processing file...
                    </div>
                  )}
                </TabsContent>
                
                <TabsContent value="sheets" className="space-y-4">
                  <Alert>
                    <AlertDescription>
                      <strong>Important:</strong> Your Google Sheet must be publicly accessible
                      <br />
                      1. Click "Share" button in Google Sheets
                      <br />
                      2. Change to "Anyone with the link can view"
                      <br />
                      3. Copy the full URL from your browser
                    </AlertDescription>
                  </Alert>
                  
                  <div className="space-y-2">
                    <Label htmlFor="sheets-url">Google Sheets URL</Label>
                    <Input
                      id="sheets-url"
                      placeholder="https://docs.google.com/spreadsheets/d/1ABC.../edit"
                      value={googleSheetsUrl}
                      onChange={(e) => setGoogleSheetsUrl(e.target.value)}
                      disabled={isUploading}
                    />
                    <p className="text-xs text-muted-foreground">
                      Paste the complete URL from your browser address bar
                    </p>
                  </div>
                  
                  <Button 
                    onClick={handleGoogleSheetsImport} 
                    disabled={isUploading || !googleSheetsUrl}
                    className="w-full"
                  >
                    {isUploading ? (
                      <>
                        <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                        Importing...
                      </>
                    ) : (
                      <>
                        <Download className="h-4 w-4 mr-2" />
                        Import from Google Sheets
                      </>
                    )}
                  </Button>
                </TabsContent>
              </Tabs>
            </DialogContent>
          </Dialog>
        </div>
      </div>

      {!hasData ? (
        <Card className="p-12">
          <div className="text-center space-y-4">
            <div className="flex justify-center">
              <div className="rounded-full bg-primary/10 p-6">
                <BarChart3 className="h-12 w-12 text-primary" />
              </div>
            </div>
            <div>
              <h3 className="text-2xl font-semibold mb-2">No Data Available</h3>
              <p className="text-muted-foreground mb-6 max-w-md mx-auto">
                Upload a CSV file or import from Google Sheets to start analyzing student performance data
              </p>
              <Button size="lg" onClick={() => setShowUploadDialog(true)}>
                <Upload className="h-5 w-5 mr-2" />
                Upload Student Data
              </Button>
            </div>
            <div className="mt-8 text-left max-w-2xl mx-auto">
              <h4 className="font-semibold mb-3">CSV Format Example:</h4>
              <div className="bg-muted p-4 rounded-lg font-mono text-sm overflow-x-auto">
                <div>student_id,name,email,weekly_self_study_hours,attendance_percentage,assignments_submitted,class_participation,total_score</div>
                <div>STU001,John Doe,john@example.com,12.0,75.5,15,7.0,70.0</div>
                <div>STU002,Jane Smith,jane@example.com,18.0,85.0,18,8.5,82.0</div>
              </div>
            </div>
          </div>
        </Card>
      ) : isLoading ? (
        <div className="flex items-center justify-center py-20">
          <Loader2 className="h-12 w-12 animate-spin text-primary" />
        </div>
      ) : kpis ? (
        <>
          {/* KPI Cards */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Students</CardTitle>
            <Users className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{kpis?.total_students ?? 0}</div>
            <p className="text-xs text-muted-foreground">Analyzed students</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Pass Rate</CardTitle>
            <CheckCircle2 className="h-4 w-4 text-green-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{(kpis?.pass_rate ?? 0).toFixed(1)}%</div>
            <p className="text-xs text-muted-foreground">
              {kpis?.pass_count ?? 0} students passing
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">At Risk</CardTitle>
            <AlertTriangle className="h-4 w-4 text-orange-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{kpis?.at_risk_count ?? 0}</div>
            <p className="text-xs text-muted-foreground">
              {(kpis?.at_risk_rate ?? 0).toFixed(1)}% need intervention
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Avg Score</CardTitle>
            <TrendingUp className="h-4 w-4 text-blue-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{(kpis?.avg_total_score ?? 0).toFixed(1)}</div>
            <p className="text-xs text-muted-foreground">Overall performance</p>
          </CardContent>
        </Card>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        <Card>
          <CardHeader>
            <CardTitle>Grade Distribution</CardTitle>
            <CardDescription>Predicted grade breakdown</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={Object.entries(kpis?.grade_distribution ?? {}).map(([grade, count]) => ({ grade, count }))}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="grade" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="count" fill="#8884d8" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Risk Distribution</CardTitle>
            <CardDescription>Student risk levels</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={Object.entries(kpis?.risk_distribution ?? {}).map(([level, count]) => ({ name: level, value: count }))}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {Object.entries(kpis?.risk_distribution ?? {}).map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={['#ef4444', '#f59e0b', '#10b981'][index % 3]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* At-Risk Students Table */}
      <Card>
        <CardHeader>
          <CardTitle>At-Risk Students ({atRiskStudents.length})</CardTitle>
          <CardDescription>Students requiring immediate attention</CardDescription>
        </CardHeader>
        <CardContent>
          {atRiskStudents.length === 0 ? (
            <div className="text-center py-8 text-muted-foreground">
              <CheckCircle2 className="h-12 w-12 mx-auto mb-3 text-green-500" />
              <p>No at-risk students identified! All students are performing well.</p>
            </div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Student ID</TableHead>
                  <TableHead>Name</TableHead>
                  <TableHead>Risk Level</TableHead>
                  <TableHead>Predicted Grade</TableHead>
                  <TableHead>Attendance</TableHead>
                  <TableHead>Assignments</TableHead>
                  <TableHead>Study Hours</TableHead>
                  <TableHead>Recommendations</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {atRiskStudents.map((student) => (
                  <TableRow key={student.student_id}>
                    <TableCell className="font-medium">{student.student_id}</TableCell>
                    <TableCell>{student.name}</TableCell>
                    <TableCell>
                      <Badge variant={student.risk_level === 'High' ? 'destructive' : 'default'}>
                        {student.risk_level}
                      </Badge>
                    </TableCell>
                    <TableCell>{student.predicted_grade}</TableCell>
                    <TableCell>{student.attendance_percentage.toFixed(1)}%</TableCell>
                    <TableCell>{student.assignments_submitted}/20</TableCell>
                    <TableCell>{student.weekly_self_study_hours.toFixed(1)}h</TableCell>
                    <TableCell className="max-w-xs truncate" title={student.recommendations}>
                      {student.recommendations}
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>
        </>
      ) : null}
    </div>
  );
};

export default Dashboard;