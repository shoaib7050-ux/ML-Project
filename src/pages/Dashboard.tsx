import { Card } from "@/components/ui/card";
import { Users, TrendingUp, AlertTriangle, CheckCircle2 } from "lucide-react";

const Dashboard = () => {
  const stats = [
    {
      title: "Total Students",
      value: "1,247",
      icon: Users,
      change: "+12%",
      changeType: "positive",
    },
    {
      title: "Pass Rate",
      value: "78.4%",
      icon: CheckCircle2,
      change: "+3.2%",
      changeType: "positive",
    },
    {
      title: "At Risk",
      value: "89",
      icon: AlertTriangle,
      change: "-5%",
      changeType: "positive",
    },
    {
      title: "Avg Performance",
      value: "74.2",
      icon: TrendingUp,
      change: "+1.8%",
      changeType: "positive",
    },
  ];

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold mb-2">Faculty Dashboard</h1>
        <p className="text-muted-foreground">
          Monitor cohort performance and identify students who need support.
        </p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {stats.map((stat, index) => (
          <Card key={index} className="p-6 shadow-soft hover:shadow-medium transition-shadow">
            <div className="flex items-center justify-between mb-4">
              <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-primary/10 text-primary">
                <stat.icon className="h-6 w-6" />
              </div>
              <span className={`text-sm font-medium ${stat.changeType === "positive" ? "text-success" : "text-destructive"}`}>
                {stat.change}
              </span>
            </div>
            <h3 className="text-2xl font-bold mb-1">{stat.value}</h3>
            <p className="text-sm text-muted-foreground">{stat.title}</p>
          </Card>
        ))}
      </div>

      {/* Placeholder for charts and tables */}
      <div className="grid lg:grid-cols-2 gap-8">
        <Card className="p-6 shadow-soft">
          <h3 className="text-lg font-semibold mb-4">Performance Trends</h3>
          <div className="h-64 flex items-center justify-center bg-muted/30 rounded-lg">
            <p className="text-muted-foreground">Chart visualization coming soon</p>
          </div>
        </Card>

        <Card className="p-6 shadow-soft">
          <h3 className="text-lg font-semibold mb-4">At-Risk Students</h3>
          <div className="h-64 flex items-center justify-center bg-muted/30 rounded-lg">
            <p className="text-muted-foreground">Student list coming soon</p>
          </div>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;
