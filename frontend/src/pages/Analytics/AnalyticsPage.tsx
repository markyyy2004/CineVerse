import React, { useEffect, useState } from 'react';
import { BarChart3, RefreshCw } from 'lucide-react';
import { analyticsService } from '../../services/analyticsService';
import { AnalyticsSummary } from '../../types';
import { mockAnalyticsSummary } from '../../services/mockData';
import { AnalyticsCharts } from '../../components/analytics/AnalyticsCharts';
import { Button } from '../../components/ui/Button';

export const AnalyticsPage: React.FC = () => {
  const [summary, setSummary] = useState<AnalyticsSummary>(mockAnalyticsSummary);
  const [isLoading, setIsLoading] = useState(false);

  const loadAnalytics = async () => {
    setIsLoading(true);
    const res = await analyticsService.getDashboardAnalytics();
    if (res.data) {
      setSummary(res.data);
    }
    setIsLoading(false);
  };

  useEffect(() => {
    loadAnalytics();
  }, []);

  return (
    <div className="space-y-8 text-left">
      {/* Header */}
      <div className="flex items-center justify-between border-b border-slate-800 pb-6">
        <div>
          <h1 className="text-3xl font-black font-heading text-slate-100 flex items-center gap-3">
            <BarChart3 className="w-8 h-8 text-rose-500" />
            <span>Executive Analytics BI Dashboard</span>
          </h1>
          <p className="text-xs text-slate-400 mt-1">Real-time metrics on user growth, movie engagement, and genre preferences</p>
        </div>

        <Button
          onClick={loadAnalytics}
          variant="outline"
          size="sm"
          isLoading={isLoading}
          leftIcon={<RefreshCw className="w-4 h-4" />}
        >
          Refresh BI Data
        </Button>
      </div>

      <AnalyticsCharts summary={summary} />
    </div>
  );
};
