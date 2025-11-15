import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { ArrowRight, BarChart3, TrendingUp, Shield, Zap, Users, Target } from "lucide-react";
import { useNavigate } from "react-router-dom";

const Index = () => {
  const navigate = useNavigate();

  const features = [
    {
      icon: BarChart3,
      title: "Accurate Predictions",
      description: "ML-powered predictions with 90%+ accuracy using SHAP explainability",
    },
    {
      icon: TrendingUp,
      title: "Early Intervention",
      description: "Identify at-risk students early with actionable recommendations",
    },
    {
      icon: Shield,
      title: "Data Privacy",
      description: "Secure, compliant handling of sensitive student information",
    },
    {
      icon: Zap,
      title: "Real-time Insights",
      description: "Instant predictions and what-if scenarios for quick decision making",
    },
    {
      icon: Users,
      title: "Cohort Analytics",
      description: "Comprehensive dashboard with class and cohort-level metrics",
    },
    {
      icon: Target,
      title: "Targeted Actions",
      description: "Personalized intervention suggestions based on top risk factors",
    },
  ];

  return (
    <div className="flex flex-col min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-br from-primary via-primary/90 to-accent py-20 md:py-32">
        <div className="absolute inset-0 bg-grid-white/10 [mask-image:linear-gradient(0deg,transparent,white)]" />
        <div className="container relative mx-auto px-4 text-center">
          <div className="animate-fade-in">
            <h1 className="text-4xl md:text-6xl font-bold text-primary-foreground mb-6 leading-tight">
              Predict Student Outcomes
              <br />
              <span className="text-3xl md:text-5xl">in Seconds</span>
            </h1>
            <p className="text-lg md:text-xl text-primary-foreground/90 mb-8 max-w-2xl mx-auto">
              Leverage AI to identify at-risk students early, understand key factors,
              and take action with personalized intervention plans.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button
                size="lg"
                variant="secondary"
                onClick={() => navigate("/predict")}
                className="text-lg px-8 py-6 shadow-large hover:scale-105 transition-transform"
              >
                Try the Predictor
                <ArrowRight className="ml-2 h-5 w-5" />
              </Button>
              <Button
                size="lg"
                variant="outline"
                onClick={() => navigate("/dashboard")}
                className="text-lg px-8 py-6 bg-primary-foreground/10 border-primary-foreground/20 text-primary-foreground hover:bg-primary-foreground/20"
              >
                View Demo Dashboard
              </Button>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-background">
        <div className="container mx-auto px-4">
          <div className="text-center mb-16 animate-slide-up">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              Everything You Need to Support Students
            </h2>
            <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
              Comprehensive tools for faculty and administrators to monitor, analyze, and
              improve student success rates.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {features.map((feature, index) => (
              <Card
                key={index}
                className="p-6 hover:shadow-medium transition-all duration-300 hover:-translate-y-1 animate-scale-in border-2"
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <div className="flex items-start space-x-4">
                  <div className="flex-shrink-0">
                    <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-primary/10 text-primary">
                      <feature.icon className="h-6 w-6" />
                    </div>
                  </div>
                  <div>
                    <h3 className="font-semibold text-lg mb-2">{feature.title}</h3>
                    <p className="text-muted-foreground text-sm">{feature.description}</p>
                  </div>
                </div>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-muted/30">
        <div className="container mx-auto px-4 text-center">
          <div className="max-w-3xl mx-auto">
            <h2 className="text-3xl md:text-4xl font-bold mb-6">
              Ready to Transform Student Success?
            </h2>
            <p className="text-lg text-muted-foreground mb-8">
              Start making data-driven decisions today with our AI-powered prediction platform.
            </p>
            <Button
              size="lg"
              onClick={() => navigate("/predict")}
              className="text-lg px-8 py-6 shadow-medium hover:scale-105 transition-transform"
            >
              Get Started Now
              <ArrowRight className="ml-2 h-5 w-5" />
            </Button>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Index;
