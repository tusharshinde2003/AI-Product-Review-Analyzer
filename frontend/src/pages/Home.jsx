import { useState } from "react";

import UrlInput from "../components/UrlInput";
import PulseCard from "../components/PulseCard";
import SummaryCard from "../components/SummaryCard";
import DeepDiveCard from "../components/DeepDiveCard";
import FakeReviewCard from "../components/FakeReviewCard";

import { analyzeProduct } from "../services/api";

export default function Home() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async (url) => {
    if (!url || !url.startsWith("http")) {
      alert("Please enter a valid product URL");
      return;
    }

    setLoading(true);
    setResult(null);

    try {
      const data = await analyzeProduct(url);
      console.log("✅ Backend response:", data);
      setResult(data);
    } catch (error) {
      console.error("❌ API Error:", error);
      alert("Backend not responding. Is FastAPI running?");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 to-white">
      
      {/* URL INPUT */}
      <div className="pt-28 flex justify-center">
        <UrlInput onAnalyze={handleAnalyze} loading={loading} />
      </div>

      {/* LOADING STATE */}
      {loading && (
        <p className="text-center mt-10 text-gray-500">
          Analyzing reviews, please wait...
        </p>
      )}

      {/* RESULTS */}
      {result && (
        <div className="max-w-7xl mx-auto px-6 py-16">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">

            {/* SENTIMENT PULSE */}
            <PulseCard sentiment={result.sentiment} />

            {/* SUMMARY */}
            <SummaryCard summary={result.summary} />

            {/* DEEP DIVE */}
            <DeepDiveCard keywords={result.keywords} />

            {/* FAKE REVIEW */}
            <FakeReviewCard data={result.fake_review_analysis} />

          </div>
        </div>
      )}
    </div>
  );
}
