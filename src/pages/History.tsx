import { Card } from "@/components/ui/card";

const History = () => {
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold mb-2">Prediction History</h1>
        <p className="text-muted-foreground">
          View and manage past student predictions with filtering options.
        </p>
      </div>

      <Card className="p-8 shadow-soft">
        <div className="text-center text-muted-foreground">
          <p>Prediction history list coming soon</p>
          <p className="text-sm mt-2">Search, filter, and export prediction records</p>
        </div>
      </Card>
    </div>
  );
};

export default History;
