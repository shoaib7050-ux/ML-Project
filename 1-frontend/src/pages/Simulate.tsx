import { Card } from "@/components/ui/card";

const Simulate = () => {
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold mb-2">What-If Simulator</h1>
        <p className="text-muted-foreground">
          Explore how changes in student behavior affect predicted outcomes.
        </p>
      </div>

      <Card className="p-8 shadow-soft">
        <div className="text-center text-muted-foreground">
          <p>Interactive simulator coming soon</p>
          <p className="text-sm mt-2">Adjust sliders to see real-time prediction changes</p>
        </div>
      </Card>
    </div>
  );
};

export default Simulate;
